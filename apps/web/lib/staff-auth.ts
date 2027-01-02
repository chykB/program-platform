import { randomBytes, randomUUID, timingSafeEqual } from "node:crypto";

import { createOTP } from "@better-auth/utils/otp";
import { makeSignature, symmetricDecrypt, symmetricEncrypt } from "better-auth/crypto";
import type { Pool, PoolClient } from "pg";

import { reserveAccountBudget, transaction } from "./account-rate-limit";
import { getAuthRuntime, verifyPassword } from "./auth";
import { authNoStore, readCookie, sessionCookie } from "./session-boundary";

const headers = { ...authNoStore, "Referrer-Policy": "no-referrer" };
const enrollmentMinutes = 10;
const periodSeconds = 30;
const sessionSeconds = 43_200;
const recoverySeconds = 600;
export const staffActions = ["staff-enroll", "staff-confirm", "staff-reauth", "staff-recover"] as const;
export type StaffAction = typeof staffActions[number];

type Runtime = ReturnType<typeof getAuthRuntime>;
type Factor = {
  secret: string | null;
  recovery_codes: string | null;
  verified: boolean;
  recovering: boolean;
  last_step: string;
  pending_session_id: string | null;
  pending_secret: string | null;
  pending_until: Date | null;
};
type Credential = { password: string; security_version: string };

function result(status: number, body: object = {}, cookie?: string) {
  const responseHeaders = new Headers(headers);
  if (cookie) responseHeaders.set("Set-Cookie", cookie);
  if (status === 429) responseHeaders.set("Retry-After", "900");
  return Response.json(body, { status, headers: responseHeaders });
}

export async function sessionState(
  database: Pool | PoolClient, id: string, accountId: string, lockSession = false,
) {
  const state = await database.query<{
    name: string;
    email: string;
    restricted: boolean;
    factor_status: "unconfigured" | "verified" | null;
    password_verified_at: Date | null;
    mfa_verified_at: Date | null;
  }>(`
    SELECT u.name, u.email, (s.recovery_only OR coalesce(f.recovering, false) OR
      (coalesce(f.verified, false) AND s.staff_security_version IS DISTINCT FROM u.security_version)) AS restricted,
      CASE WHEN f.verified THEN 'verified'
        WHEN f.account_id IS NOT NULL AND NOT f.recovering THEN 'unconfigured' END AS factor_status,
      CASE WHEN f.verified AND s.staff_security_version=u.security_version THEN s.staff_password_at END AS password_verified_at,
      CASE WHEN f.verified AND s.staff_security_version=u.security_version THEN s.staff_mfa_at END AS mfa_verified_at
    FROM auth.session s JOIN auth."user" u ON u.id=s."userId"
    LEFT JOIN auth.staff_factor f ON f.account_id=u.id
    WHERE s.id=$1 AND u.id=$2 AND s."expiresAt">clock_timestamp() AND u.active AND u."emailVerified"
    ${lockSession ? "FOR SHARE OF s" : ""}
  `, [id, accountId]);
  return state.rows[0] ?? null;
}

async function rotateSession(
  client: PoolClient, secret: string, id: string, prior: string,
  assurance: { checkedAt: Date; version: string } | null, revokeAll: boolean,
) {
  const recovery = assurance === null;
  const token = randomBytes(32).toString("base64url");
  const signature = await makeSignature(token, secret);
  const age = recovery ? recoverySeconds : sessionSeconds;
  const cookie = sessionCookie + "=" + encodeURIComponent(token + "." + signature) +
    "; Max-Age=" + age + "; Path=/; Secure; HttpOnly; SameSite=Lax";
  const removed = await client.query(`
    DELETE FROM auth.session WHERE id=$1 AND "userId"=$2 AND "expiresAt">clock_timestamp()
  `, [prior, id]);
  if (removed.rowCount !== 1) throw new Error("Staff session was invalidated.");
  if (revokeAll) await client.query('DELETE FROM auth.session WHERE "userId"=$1', [id]);
  await client.query(`
    INSERT INTO auth.session (id, token, "userId", "expiresAt", "updatedAt", recovery_only,
      staff_password_at, staff_mfa_at, staff_security_version)
    VALUES ($1,$2,$3,clock_timestamp()+make_interval(secs => $4),clock_timestamp(),$5,$6,$6,$7)
  `, [randomUUID(), token, id, age, recovery, assurance?.checkedAt ?? null, assurance?.version ?? null]);
  return cookie;
}

async function verifiedStep(secret: string, code: string, now: Date, lastStep: bigint) {
  const counter = BigInt(Math.floor(now.getTime() / (periodSeconds * 1000)));
  const otp = createOTP(secret);
  let used: bigint | null = null;
  for (const step of [counter - BigInt(1), counter, counter + BigInt(1)]) {
    const same = timingSafeEqual(Buffer.from(code), Buffer.from(await otp.hotp(Number(step))));
    if (same && step > lastStep) used = step;
  }
  return used;
}

async function recover(
  client: PoolClient, runtime: Runtime, factor: Factor, code: string, id: string,
  prior: string,
) {
  if ((!factor.verified && !factor.recovering) || !factor.recovery_codes) return result(401);
  const codes: string[] = JSON.parse(await symmetricDecrypt({ key: runtime.secret, data: factor.recovery_codes }));
  const remaining = codes.filter((value) => !timingSafeEqual(Buffer.from(value), Buffer.from(code)));
  if (remaining.length === codes.length) return result(401);
  const retained = await symmetricEncrypt({ key: runtime.secret, data: JSON.stringify(remaining) });
  await client.query(`
    UPDATE auth.staff_factor SET verified=false, recovering=true, secret=NULL, recovery_codes=$2,
      pending_session_id=NULL, pending_secret=NULL, pending_until=NULL WHERE account_id=$1
  `, [id, retained]);
  await client.query(`
    UPDATE auth."user" SET security_version=security_version+1 WHERE id=$1
  `, [id]);
  await client.query("DELETE FROM auth.lifecycle_link WHERE account_id=$1", [id]);
  return result(200, { recoveryOnly: true }, await rotateSession(
    client, runtime.secret, id, prior, null, true,
  ));
}

export async function staffMutation(action: StaffAction, request: Headers, body: Record<string, unknown>) {
  const { password, code } = body;
  if (typeof password !== "string" || password.length < 1 || password.length > 256 ||
      [...password].length > 128) return result(400);
  if (action !== "staff-enroll" && (typeof code !== "string" ||
      !(action === "staff-recover" ? /^[A-Za-z0-9_-]{16}$/ : /^[0-9]{6}$/).test(code))) return result(400);
  const cookie = readCookie(request);
  if (!cookie) return result(401);
  const runtime = getAuthRuntime();
  const session = await runtime.auth.api.getSession({ headers: new Headers({ cookie }) });
  if (!session?.user.active || !session.user.emailVerified || !session.user.email.endsWith(".test")) return result(401);
  const id = session.user.id;
  const prior = session.session.id;
  const refund = await reserveAccountBudget(runtime.database, runtime.secret, "signIn", session.user.email);
  if (!refund) return result(429);
  const credentials = await runtime.database.query<Credential>(`
    SELECT a.password,u.security_version FROM auth.account a JOIN auth."user" u ON u.id=a."userId"
    WHERE u.id=$1 AND a."providerId"='credential' AND a."accountId"=u.id
  `, [id]);
  const credential = credentials.rows[0];
  if (!credential?.password || !await verifyPassword({ hash: credential.password, password })) return result(401);
  const checkedAt = new Date();

  return transaction(runtime.database, async (client) => {
    // Match the account lifecycle lock order so reset, suspension and rotation serialize.
    const account = await client.query(`
      SELECT id FROM auth."user" WHERE id=$1 AND security_version=$2 AND active AND "emailVerified" FOR UPDATE
    `, [id, credential.security_version]);
    if (!account.rowCount) return result(401);
    const current = await client.query<{ recovery_only: boolean; now: Date }>(`
      SELECT recovery_only, clock_timestamp() AS now FROM auth.session
      WHERE id=$1 AND "userId"=$2 AND "expiresAt">clock_timestamp() FOR UPDATE
    `, [prior, id]);
    if (!current.rowCount) return result(401);
    const { recovery_only: restricted, now } = current.rows[0];
    const factors = await client.query<Factor>("SELECT * FROM auth.staff_factor WHERE account_id=$1 FOR UPDATE", [id]);
    const factor = factors.rows[0];
    if (!factor || (restricted && !factor.recovering)) return result(401);
    const key = runtime.secret;
    if (action === "staff-enroll") {
      if (factor.verified || factor.recovering !== restricted) return result(401);
      const secret = randomBytes(24).toString("base64url");
      await client.query(`
        UPDATE auth.staff_factor SET pending_session_id=$2, pending_secret=$3,
          pending_until=clock_timestamp()+make_interval(mins => $4) WHERE account_id=$1
      `, [id, prior, await symmetricEncrypt({ key, data: secret }), enrollmentMinutes]);
      await refund(client);
      return result(200, { totpURI: createOTP(secret).url("Program Platform", session.user.email) });
    }
    if (typeof code !== "string") return result(400);
    if (action === "staff-recover") {
      if (restricted) return result(401);
      const recovered = await recover(client, runtime, factor, code, id, prior);
      if (recovered.ok) await refund(client);
      return recovered;
    }
    const enrolling = action === "staff-confirm";
    const encrypted = enrolling
      ? !factor.verified && restricted === factor.recovering && factor.pending_session_id === prior &&
        factor.pending_until && factor.pending_until > now && factor.pending_secret
      : factor.verified && !restricted && factor.secret;
    if (!encrypted) return result(401);
    const decoded = await symmetricDecrypt({ key, data: encrypted });
    const used = await verifiedStep(decoded, code, now, enrolling ? BigInt(-1) : BigInt(factor.last_step));
    if (used === null) return result(401);
    const recoveryCodes = enrolling
      ? Array.from({ length: 10 }, () => randomBytes(12).toString("base64url"))
      : null;
    if (recoveryCodes) {
      await client.query(`
        UPDATE auth.staff_factor SET secret=$2, recovery_codes=$3, verified=true, recovering=false,
          last_step=$4, pending_session_id=NULL, pending_secret=NULL, pending_until=NULL WHERE account_id=$1
      `, [id, encrypted, await symmetricEncrypt({ key, data: JSON.stringify(recoveryCodes) }), used.toString()]);
    } else {
      await client.query("UPDATE auth.staff_factor SET last_step=$2 WHERE account_id=$1", [id, used.toString()]);
    }
    const nextCookie = await rotateSession(client, key, id, prior,
      { checkedAt, version: credential.security_version }, enrolling);
    await refund(client);
    return result(200, recoveryCodes ? { recoveryCodes } : {}, nextCookie);
  });
}
