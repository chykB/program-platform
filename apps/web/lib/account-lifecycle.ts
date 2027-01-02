import { createHmac, randomBytes } from "node:crypto";
import type { PoolClient } from "pg";

import { getAuthRuntime, hashPassword, verifyPassword } from "./auth";
import { reserveAccountBudget, transaction } from "./account-rate-limit";
import { deliverLocalAccountMail } from "./local-account-mail";
import { authNoStore, readCookie, sessionCookie } from "./session-boundary";
import { sessionState, staffActions, staffMutation, type StaffAction } from "./staff-auth";

type Runtime = ReturnType<typeof getAuthRuntime>;
type LinkKind = "verify" | "reset" | "change-email";
type Account = { id: string; email: string; security_version: string; active: boolean; emailVerified: boolean };
const jsonHeaders = { ...authNoStore, "Referrer-Policy": "no-referrer" };
const clearCookie = sessionCookie + "=; Max-Age=0; Path=/; Secure; HttpOnly; SameSite=Lax";

function response(status: number, body: object = {}, cookie?: string) {
  const headers = new Headers(jsonHeaders);
  if (cookie) headers.set("Set-Cookie", cookie);
  return Response.json(body, { status, headers });
}

function limited() {
  return Response.json({}, { status: 429, headers: { ...jsonHeaders, "Retry-After": "900" } });
}

function email(value: unknown) {
  if (typeof value !== "string") return null;
  const normalized = value.trim().toLowerCase();
  return normalized.length <= 254 && /^[a-z0-9_.+-]+@[a-z0-9.-]+\.test$/.test(normalized)
    ? normalized : null;
}

function password(value: unknown, minimum: number): value is string {
  if (typeof value !== "string" || value.length > 256) return false;
  const length = [...value].length;
  return length >= minimum && length <= 128;
}

function name(value: unknown) {
  if (typeof value !== "string") return null;
  const trimmed = value.trim();
  return trimmed.length >= 1 && trimmed.length <= 120 ? trimmed : null;
}

function digest(secret: string, kind: LinkKind, value: string) {
  return createHmac("sha256", secret).update("account-link:" + kind + ":" + value).digest("hex");
}

async function issueLink(runtime: Runtime, lookup: string, kind: LinkKind, destination?: string, version?: string, sessionId?: string) {
  const token = randomBytes(32).toString("base64url");
  const expiresAt = Date.now() + (kind === "reset" ? 1800 : 86400) * 1000;
  const result = await runtime.database.query<{ destination: string }>(`
    WITH target AS (
      SELECT id, email, security_version FROM auth."user"
      WHERE email=$1 AND active AND "emailVerified"=$2
        AND ($3::bigint IS NULL OR security_version=$3::bigint)
        AND ($8::text IS NULL OR EXISTS (
          SELECT 1 FROM auth.session WHERE id=$8 AND "userId"=auth."user".id AND "expiresAt">now()
        ))
      FOR UPDATE
    )
    INSERT INTO auth.lifecycle_link (account_id, kind, digest, destination, security_version, expires_at)
    SELECT id, $4, $5, coalesce($6, email), security_version, $7 FROM target
    ON CONFLICT (account_id, kind) DO UPDATE SET
      digest=excluded.digest, destination=excluded.destination,
      security_version=excluded.security_version, expires_at=excluded.expires_at
    RETURNING destination
  `, [lookup, kind !== "verify", version ?? null, kind, digest(runtime.secret, kind, token),
    destination ?? null, new Date(expiresAt), sessionId ?? null]);
  if (result.rowCount) {
    const link = new URL("/account", runtime.origin);
    link.hash = new URLSearchParams({ action: kind, token }).toString();
    deliverLocalAccountMail({ kind, to: result.rows[0].destination, link: link.href, expiresAt });
  }
}

async function redeemLink(runtime: Runtime, kind: LinkKind, token: string, nextPassword?: string) {
  const key = digest(runtime.secret, kind, token);
  const lookup = await runtime.database.query<{ account_id: string }>(`
    SELECT account_id FROM auth.lifecycle_link WHERE kind=$1 AND digest=$2 AND expires_at>now()
  `, [kind, key]);
  if (!lookup.rowCount) return false;
  const accountId = lookup.rows[0].account_id;
  const hash = nextPassword === undefined ? null : await hashPassword(nextPassword);
  return transaction(runtime.database, async (client) => {
    const account = await client.query<Account>(
      'SELECT id,email,active,"emailVerified",security_version FROM auth."user" WHERE id=$1 FOR UPDATE',
      [accountId],
    );
    const user = account.rows[0];
    if (!user?.active || user.emailVerified !== (kind !== "verify")) return false;
    const link = await client.query<{ destination: string }>(`
      DELETE FROM auth.lifecycle_link WHERE account_id=$1 AND kind=$2 AND digest=$3
        AND expires_at>now() AND security_version=$4 RETURNING destination
    `, [user.id, kind, key, user.security_version]);
    if (!link.rowCount) return false;

    if (kind === "verify") {
      await client.query('UPDATE auth."user" SET "emailVerified"=true,"updatedAt"=now() WHERE id=$1', [user.id]);
      return true;
    }
    if (kind === "reset") {
      const changed = await client.query(`
        UPDATE auth.account SET password=$2,"updatedAt"=now()
        WHERE "userId"=$1 AND "accountId"=$1 AND "providerId"='credential'
      `, [user.id, hash]);
      if (changed.rowCount !== 1) throw new Error("Credential is unavailable.");
      await client.query('UPDATE auth."user" SET security_version=security_version+1,"updatedAt"=now() WHERE id=$1',
        [user.id]);
    } else {
      const destination = link.rows[0].destination;
      const occupied = await client.query('SELECT 1 FROM auth."user" WHERE email=$1', [destination]);
      if (occupied.rowCount) return false;
      await client.query(`
        UPDATE auth."user" SET email=$2, security_version=security_version+1, "updatedAt"=now() WHERE id=$1
      `, [user.id, destination]);
      // Record the notice before commit. The local sink has no external side effects.
      deliverLocalAccountMail({ kind: "email-change-notice", to: user.email, expiresAt: Date.now() + 86400000 });
    }
    await revokeSessions(client, user.id);
    await client.query("DELETE FROM auth.lifecycle_link WHERE account_id=$1", [user.id]);
    return true;
  });
}

function revokeSessions(client: PoolClient, accountId: string, keep?: string) {
  return client.query('DELETE FROM auth.session WHERE "userId"=$1 AND ($2::text IS NULL OR id<>$2)',
    [accountId, keep ?? null]);
}

async function liveSession(runtime: Runtime, headers: Headers) {
  const cookie = readCookie(headers);
  if (!cookie) return null;
  const session = await runtime.auth.api.getSession({ headers: new Headers({ cookie }) });
  if (!session?.user.active || !session.user.emailVerified) return null;
  const state = await sessionState(runtime.database, session.session.id, session.user.id);
  if (!state || state.restricted) return null;
  return {
    ...session,
    user: { ...session.user, name: state.name, email: state.email },
    factorStatus: state.factor_status,
  };
}

export async function getProfile(headers: Headers) {
  const session = await liveSession(getAuthRuntime(), headers);
  return session ? response(200, {
    accountId: session.user.id, name: session.user.name, email: session.user.email,
    ...(session.factorStatus && session.user.email.endsWith(".test") ? { staffFactor: session.factorStatus } : {}),
  }) : response(401);
}

async function register(runtime: Runtime, address: string, displayName: string, phrase: string) {
  try {
    await runtime.auth.api.signUpEmail({ body: { email: address, name: displayName, password: phrase } });
  } catch (error) {
    // The pinned library may report a duplicate collision as a failed create under concurrency.
    if (!(error && typeof error === "object" && "statusCode" in error && error.statusCode === 422)) throw error;
    const existing = await runtime.database.query('SELECT 1 FROM auth."user" WHERE email=$1', [address]);
    if (!existing.rowCount) throw error;
  }
  await issueLink(runtime, address, "verify");
}

async function signIn(runtime: Runtime, headers: Headers, address: string, phrase: string) {
  const budget = await reserveAccountBudget(runtime.database, runtime.secret, "signIn", address);
  if (!budget) return limited();

  const original = await runtime.database.query<Account>(
    'SELECT id,active,security_version FROM auth."user" WHERE email=$1', [address]);
  let signed: Response;
  try {
    signed = await runtime.auth.api.signInEmail({
      body: { email: address, password: phrase, rememberMe: false }, asResponse: true,
    });
  } catch (error) {
    if (error && typeof error === "object" && "statusCode" in error &&
        (error.statusCode === 401 || error.statusCode === 403)) return response(401);
    throw error;
  }
  if (signed.status === 401 || signed.status === 403) return response(401);
  if (!signed.ok) return response(503);
  const cookie = signed.headers.getSetCookie().find((value) => value.startsWith(sessionCookie + "="));
  const result: { token: string } = await signed.json();
  if (!cookie || typeof result.token !== "string") return response(503);

  const prior = readCookie(headers);
  const previous = prior ? await runtime.auth.api.getSession({ headers: new Headers({ cookie: prior }) }) : null;
  const valid = await transaction(runtime.database, async (client) => {
    // Only release the new credential if the account remained active through password verification.
    const issuedFor = original.rows[0];
    const current = await client.query<Account>(
      'SELECT id,active,security_version FROM auth."user" WHERE email=$1 FOR UPDATE', [address]);
    const active = current.rows[0];
    if (!issuedFor || !active?.active || issuedFor.id !== active.id ||
        issuedFor.security_version !== active.security_version) {
      await client.query("DELETE FROM auth.session WHERE token=$1", [result.token]);
      return false;
    }
    if (previous) {
      await client.query('DELETE FROM auth.session WHERE id=$1 AND "userId"=$2',
        [previous.session.id, previous.user.id]);
    }
    const factor = await client.query<{ verified: boolean; recovering: boolean }>(
      "SELECT verified, recovering FROM auth.staff_factor WHERE account_id=$1", [active.id]);
    const staff = factor.rows[0];
    if (staff?.verified || staff?.recovering) {
      const bounded = await client.query(`
        UPDATE auth.session SET "expiresAt"=LEAST("expiresAt", clock_timestamp()+interval '10 minutes')
        WHERE token=$1 AND "userId"=$2 AND "expiresAt">clock_timestamp()
      `, [result.token, active.id]);
      if (!bounded.rowCount) return false;
    }
    await budget(client);
    return { mfaRequired: staff?.verified, recoveryRequired: staff?.recovering };
  });
  if (!valid) return response(401);
  return response(200, valid.mfaRequired ? { mfaRequired: true } :
    valid.recoveryRequired ? { recoveryRequired: true } : {}, cookie);
}

async function updateProfile(runtime: Runtime, headers: Headers, action: string, body: Record<string, unknown>) {
  const session = await liveSession(runtime, headers);
  if (!session) return response(401);
  const id = session.user.id;

  if (action === "rename") {
    const displayName = name(body.name);
    if (!displayName) return response(400);
    const corrected = await transaction(runtime.database, async (client) => {
      // Account security changes take the account lock before updating sessions.
      const account = await client.query('SELECT id FROM auth."user" WHERE id=$1 FOR UPDATE', [id]);
      if (!account.rowCount) return false;
      const current = await sessionState(client, session.session.id, id, true);
      if (!current || current.restricted) return false;
      await client.query('UPDATE auth."user" SET name=$2, "updatedAt"=now() WHERE id=$1',
        [id, displayName]);
      return true;
    });
    return response(corrected ? 200 : 401);
  }
  if (action === "revoke-others") {
    const revoked = await transaction(runtime.database, async (client) => {
      const active = await client.query('SELECT id FROM auth."user" WHERE id=$1 AND active FOR UPDATE', [id]);
      const current = await client.query('SELECT 1 FROM auth.session WHERE id=$1 AND "userId"=$2 AND "expiresAt">now()',
        [session.session.id, id]);
      if (!active.rowCount || !current.rowCount) return false;
      await client.query('UPDATE auth."user" SET security_version=security_version+1 WHERE id=$1', [id]);
      await client.query("DELETE FROM auth.lifecycle_link WHERE account_id=$1", [id]);
      await revokeSessions(client, id, session.session.id);
      return true;
    });
    return response(revoked ? 200 : 401);
  }

  const destination = email(body.email);
  if (!destination || !password(body.password, 1)) return response(400);
  if (!await reserveAccountBudget(runtime.database, runtime.secret, "delivery", session.user.email)) return limited();
  const credential = await runtime.database.query<{ password: string; security_version: string }>(`
    SELECT a.password,u.security_version FROM auth.account a JOIN auth."user" u ON u.id=a."userId"
    WHERE u.id=$1 AND u.active AND a."providerId"='credential' AND a."accountId"=u.id
  `, [id]);
  const stored = credential.rows[0];
  if (!stored?.password || !await verifyPassword({hash: stored.password, password: body.password})) return response(401);
  if (destination !== session.user.email) {
    await issueLink(runtime, session.user.email, "change-email", destination, stored.security_version, session.session.id);
  }
  return response(202);
}

export async function accountMutation(action: string, headers: Headers, body: Record<string, unknown>) {
  if (staffActions.some((staffAction) => staffAction === action)) {
    return staffMutation(action as StaffAction, headers, body);
  }
  const runtime = getAuthRuntime();
  if (action === "sign-out") {
    const cookie = readCookie(headers);
    if (cookie) {
      const session = await runtime.auth.api.getSession({ headers: new Headers({ cookie }) });
      if (session) {
        await runtime.database.query('DELETE FROM auth.session WHERE id=$1 AND "userId"=$2',
          [session.session.id, session.user.id]);
      }
    }
    return response(200, {}, clearCookie);
  }
  if (action === "rename" || action === "revoke-others" || action === "change-email") {
    return updateProfile(runtime, headers, action, body);
  }
  if (action === "verify" || action === "reset" || action === "confirm-email-change") {
    const token = body.token;
    const kind = action === "confirm-email-change" ? "change-email" : action;
    if (typeof token !== "string" || !/^[A-Za-z0-9_-]{43}$/.test(token) ||
        (kind === "reset" && !password(body.password, 15))) return response(400);
    if (!await reserveAccountBudget(runtime.database, runtime.secret, "redeem", token)) return limited();
    try {
      const confirmed = await redeemLink(runtime, kind, token, kind === "reset" ? body.password as string : undefined);
      return response(confirmed ? 200 : 400, {}, confirmed && kind !== "verify" ? clearCookie : undefined);
    } catch (error) {
      if (kind === "change-email" && error && typeof error === "object" &&
          "code" in error && error.code === "23505") return response(400);
      throw error;
    }
  }
  const address = email(body.email);
  if (!address) return response(400);
  if (action === "sign-in") {
    return password(body.password, 1) ? signIn(runtime, headers, address, body.password) : response(400);
  }
  if (action === "register") {
    const displayName = name(body.name);
    if (!displayName || !password(body.password, 15)) return response(400);
    if (!await reserveAccountBudget(runtime.database, runtime.secret, "delivery", address)) return limited();
    await register(runtime, address, displayName, body.password);
    return response(202);
  }
  if (action === "resend" || action === "request-reset") {
    if (!await reserveAccountBudget(runtime.database, runtime.secret, "delivery", address)) return limited();
    await issueLink(runtime, address, action === "resend" ? "verify" : "reset");
    return response(202);
  }
  return response(404);
}
