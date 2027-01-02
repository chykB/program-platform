// @vitest-environment node

import { setTimeout as delay } from "node:timers/promises";

import { base32 } from "@better-auth/utils/base32";
import { createOTP } from "@better-auth/utils/otp";
import { Client } from "pg";
import { afterAll, beforeAll, expect, test, vi } from "vitest";

import { POST as verifySession } from "../app/api/internal/session/route";
import { GET, POST } from "../app/api/v1/account/route";
import { takeLocalAccountMail } from "../lib/local-account-mail";

const database = process.env.PROGRAM_PLATFORM_ACCOUNT_TEST_DATABASE_URL;
const origin = "https://127.0.0.1:18470";
const endpoint = origin + "/api/v1/account";
let client: Client;

beforeAll(async () => {
  if (!database) return;
  vi.stubEnv("PROGRAM_PLATFORM_ENVIRONMENT", "test");
  vi.stubEnv("PROGRAM_PLATFORM_WEB_ORIGIN", origin);
  vi.stubEnv("PROGRAM_PLATFORM_AUTH_DATABASE_URL", database);
  vi.stubEnv("BETTER_AUTH_SECRET", "1".repeat(64));
  vi.stubEnv("PROGRAM_PLATFORM_AUTH_SERVICE_SECRET", "2".repeat(64));
  client = new Client({ connectionString: database });
  await client.connect();
});
afterAll(async () => {
  if (client) await client.end();
  vi.unstubAllEnvs();
});

function post(action: string, values: object = {}, cookie?: string, extra?: HeadersInit) {
  const headers = new Headers(extra);
  if (!headers.has("Origin")) headers.set("Origin", origin);
  headers.set("Content-Type", "application/json");
  headers.set("X-Program-Account", "1");
  if (cookie) headers.set("Cookie", cookie);
  return POST(new Request(endpoint, { method: "POST", headers, body: JSON.stringify({ action, ...values }) }));
}

function profile(cookie?: string, extra?: HeadersInit) {
  const headers = new Headers(extra);
  if (cookie) headers.set("Cookie", cookie);
  return GET(new Request(endpoint, { headers }));
}

function tokenFrom(to: string, kind: "verify" | "reset" | "change-email") {
  const message = takeLocalAccountMail(to, kind);
  expect(Boolean(message?.link)).toBe(true);
  const link = new URL(message!.link!);
  expect(link.origin).toBe(origin);
  expect(link.pathname).toBe("/account");
  expect(link.search).toBe("");
  const token = new URLSearchParams(link.hash.slice(1)).get("token");
  expect(Boolean(token)).toBe(true);
  return token!;
}

async function signIn(email: string, password: string, prior?: string) {
  const result = await post("sign-in", { email, password }, prior);
  expect(result.status).toBe(200);
  expect(await result.json()).toEqual({});
  expect(result.headers.get("cache-control")).toBe("private, no-store");
  const header = result.headers.get("set-cookie") ?? "";
  for (const value of ["__Host-program-session=", "Secure", "HttpOnly", "SameSite=Lax", "Path=/"]) {
    expect(header.includes(value)).toBe(true);
  }
  expect(/domain|max-age/i.test(header)).toBe(false);
  return header.split(";")[0];
}

test("rejects hosted mode and browser mutations lacking the origin or required header", async () => {
  const previous = process.env.PROGRAM_PLATFORM_ENVIRONMENT;
  vi.stubEnv("PROGRAM_PLATFORM_ENVIRONMENT", "staging");
  expect((await post("register")).status).toBe(404);
  vi.stubEnv("PROGRAM_PLATFORM_ENVIRONMENT", "test");
  vi.stubEnv("PROGRAM_PLATFORM_WEB_ORIGIN", origin);
  expect((await post("register", {}, undefined, { Origin: "https://different.example.test" })).status).toBe(403);
  expect((await post("register", {}, undefined, { "Sec-Fetch-Site": "cross-site" })).status).toBe(403);
  expect((await POST(new Request(endpoint, { method: "POST", headers: { Origin: origin } }))).status).toBe(403);
  expect((await POST(new Request(endpoint, {
    method: "POST", headers: { Origin: origin, "Content-Type": "application/json", "X-Program-Account": "1" },
    body: JSON.stringify({ action: "register", email: "x".repeat(4096) }),
  }))).status).toBe(400);
  vi.stubEnv("PROGRAM_PLATFORM_ENVIRONMENT", previous);
});

test.skipIf(!database)("enforces the full synthetic account lifecycle against PostgreSQL", async () => {
  const email = "lifecycle@identity.test";
  const password = "a synthetic account password";
  const nextPassword = "next synthetic password 🔑";
  const registration = { email, password, name: "Local Learner" };
  expect((await post("register", { ...registration, email: "real@example.com" })).status).toBe(400);
  const created = await post("register", registration);
  expect(created.status).toBe(202);
  expect(await created.json()).toEqual({});
  expect(created.headers.has("set-cookie")).toBe(false);
  expect((await post("sign-in", { email, password })).status).toBe(401);
  const firstVerification = tokenFrom(email, "verify");

  const resend = await post("resend", { email });
  expect(resend.status).toBe(202);
  const verification = tokenFrom(email, "verify");
  expect((await post("verify", { token: firstVerification })).status).toBe(400);
  const confirmed = await Promise.all([post("verify", { token: verification }), post("verify", { token: verification })]);
  expect(confirmed.map((result) => result.status).sort()).toEqual([200, 400]);
  expect(confirmed.some((result) => result.headers.has("set-cookie"))).toBe(false);

  const duplicate = await post("register", { ...registration, email: email.toUpperCase() });
  expect(duplicate.status).toBe(202);
  expect(await duplicate.json()).toEqual({});
  expect((await client.query('SELECT count(*) FROM auth."user" WHERE email=$1', [email])).rows[0].count).toBe("1");
  const cookie = await signIn(email, password);
  const initial = await profile(cookie);
  const accountId = (await initial.json()).accountId;
  expect(initial.headers.get("referrer-policy")).toBe("no-referrer");
  const replacement = await signIn(email, password, cookie);
  expect((await profile(cookie)).status).toBe(401);

  expect((await post("rename", { name: "Updated Learner", active: false }, replacement)).status).toBe(200);
  expect(await (await profile(replacement)).json()).toEqual({ accountId, name: "Updated Learner", email });
  const another = await signIn(email, password);
  expect((await post("revoke-others", {}, another)).status).toBe(200);
  expect((await profile(replacement)).status).toBe(401);
  expect((await profile(another)).status).toBe(200);
  const logout = await post("sign-out", {}, another);
  expect(logout.status).toBe(200);
  expect(logout.headers.get("set-cookie")).toContain("Max-Age=0");
  expect((await profile(another)).status).toBe(401);

  await client.query("DELETE FROM auth.rate_budget");
  const resetSession = await signIn(email, password);
  const requestKnown = await post("request-reset", { email });
  const requestUnknown = await post("request-reset", { email: "missing@identity.test" });
  expect(requestKnown.status).toBe(requestUnknown.status);
  expect(await requestKnown.json()).toEqual(await requestUnknown.json());
  const token = tokenFrom(email, "reset");
  const stored = await client.query("SELECT digest,extract(epoch FROM (expires_at - now())) AS seconds FROM auth.lifecycle_link WHERE kind='reset'");
  expect(stored.rows[0].digest === token).toBe(false);
  expect(Number(stored.rows[0].seconds)).toBeGreaterThan(1750);
  const resets = await Promise.all([post("reset", { token, password: nextPassword }), post("reset", { token, password: nextPassword })]);
  expect(resets.map((result) => result.status).sort()).toEqual([200, 400]);
  expect((await profile(resetSession)).status).toBe(401);
  expect((await post("sign-in", { email, password })).status).toBe(401);
  const changed = await signIn(email, nextPassword);
  await post("request-reset", { email });
  const expired = tokenFrom(email, "reset");
  await client.query("UPDATE auth.lifecycle_link SET expires_at=now()-interval '1 second' WHERE kind='reset'");
  expect((await post("reset", { token: expired, password })).status).toBe(400);
  expect((await profile(changed)).status).toBe(200);

  const newEmail = "changed@identity.test";
  expect((await post("change-email", { email: newEmail, password: nextPassword }, changed)).status).toBe(202);
  expect((await (await profile(changed)).json()).email).toBe(email);
  const changeToken = tokenFrom(newEmail, "change-email");
  expect((await post("confirm-email-change", { token: changeToken })).status).toBe(200);
  expect(takeLocalAccountMail(email, "email-change-notice")?.kind).toBe("email-change-notice");
  expect((await profile(changed)).status).toBe(401);
  const reauthenticated = await signIn(newEmail, nextPassword);
  expect((await (await profile(reauthenticated)).json()).accountId).toBe(accountId);

  await post("request-reset", { email: newEmail });
  const beforeSuspension = tokenFrom(newEmail, "reset");
  await client.query('UPDATE auth."user" SET active=false WHERE id=$1', [accountId]);
  expect((await profile(reauthenticated)).status).toBe(401);
  expect((await post("sign-in", { email: newEmail, password: nextPassword })).status).toBe(401);
  await client.query('UPDATE auth."user" SET active=true WHERE id=$1', [accountId]);
  expect((await profile(reauthenticated)).status).toBe(401);
  expect((await post("reset", { token: beforeSuspension, password })).status).toBe(400);
  await signIn(newEmail, nextPassword);
}, 25_000);

test.skipIf(!database)("shares atomic per-identifier and trusted loopback budgets", async () => {
  await client.query("DELETE FROM auth.rate_budget");
  const password = "a synthetic account password";
  const bursts = await Promise.all(Array.from({ length: 8 }, (_, index) =>
    post("sign-in", { email: "absent@identity.test", password }, undefined, { "X-Forwarded-For": "192.0.2." + index })));
  expect(bursts.filter((result) => result.status === 401)).toHaveLength(5);
  expect(bursts.filter((result) => result.status === 429)).toHaveLength(3);
  await client.query("DELETE FROM auth.rate_budget");
  const requests = await Promise.all(Array.from({ length: 22 }, (_, index) =>
    post("request-reset", { email: "absent" + index + "@identity.test" })));
  expect(requests.filter((result) => result.status === 202)).toHaveLength(20);
  expect(requests.filter((result) => result.status === 429)).toHaveLength(2);
  const keys = await client.query("SELECT key, expires_at FROM auth.rate_budget");
  expect(keys.rows.every((item) => /^[a-f0-9]{64}$/.test(item.key))).toBe(true);
  await client.query("UPDATE auth.rate_budget SET expires_at=now()-interval '1 second'");
  expect((await post("request-reset", { email: "absent0@identity.test" })).status).toBe(202);
}, 15_000);

test.skipIf(!database)("scopes account reads and writes to the verified session despite forged roles and targets", async () => {
  await client.query("DELETE FROM auth.rate_budget");
  const password = "a separate synthetic test password";
  const alice = "scope-alice@identity.test";
  const bob = "scope-bob@identity.test";
  for (const [email, name] of [[alice, "Alice"], [bob, "Bob"]]) {
    expect((await post("register", { email, name, password })).status).toBe(202);
    expect((await post("verify", { token: tokenFrom(email, "verify") })).status).toBe(200);
  }

  const aliceCookie = await signIn(alice, password);
  const bobCookie = await signIn(bob, password);
  const bobOtherSession = await signIn(bob, password);
  const aliceProfile = await (await profile(aliceCookie)).json();
  const bobProfile = await (await profile(bobCookie)).json();
  expect(aliceProfile.accountId).not.toBe(bobProfile.accountId);

  const forgedHeaders = {
    "X-User-Id": bobProfile.accountId,
    "X-Account-Id": bobProfile.accountId,
    "X-Role": "owner",
  };
  const forgedTarget = { accountId: bobProfile.accountId, userId: bobProfile.accountId, role: "owner" };

  expect((await profile(undefined, forgedHeaders)).status).toBe(401);
  expect((await post("rename", { ...forgedTarget, name: "Attempted update" }, undefined, forgedHeaders)).status).toBe(401);
  expect(await (await profile(aliceCookie, forgedHeaders)).json()).toEqual(aliceProfile);

  const update = await post("rename", { ...forgedTarget, name: "Alice updated" }, aliceCookie, forgedHeaders);
  expect(update.status).toBe(200);
  expect(await (await profile(aliceCookie)).json()).toEqual({ ...aliceProfile, name: "Alice updated" });
  expect(await (await profile(bobCookie)).json()).toEqual(bobProfile);

  for (const action of ["grant-role", "suspend", "restore", "export", "delete", "accept-policy"]) {
    const denied = await post(action, forgedTarget, aliceCookie, forgedHeaders);
    expect(denied.status).toBe(400);
    expect(denied.headers.get("cache-control")).toBe("private, no-store");
    expect(await denied.text()).toBe("");
  }
  expect((await post("revoke-others", forgedTarget, aliceCookie, forgedHeaders)).status).toBe(200);
  expect(await (await profile(bobOtherSession)).json()).toEqual(bobProfile);
}, 15_000);

test.skipIf(!database)("rejects a name correction when email verification is lost before the write", async () => {
  await client.query("DELETE FROM auth.rate_budget");
  const email = "correction-race@identity.test";
  const password = "a synthetic correction test password";
  expect((await post("register", { email, name: "Original name", password })).status).toBe(202);
  expect((await post("verify", { token: tokenFrom(email, "verify") })).status).toBe(200);
  const cookie = await signIn(email, password);

  await client.query("BEGIN");
  let correction: Promise<Response> | undefined;
  try {
    await client.query('UPDATE auth."user" SET "emailVerified"=false WHERE email=$1', [email]);
    correction = post("rename", { name: "Disallowed name" }, cookie);
    let awaitingAccountLock = false;
    for (let attempt = 0; attempt < 100; attempt++) {
      const state = await client.query<{ blocked: boolean }>(`
        SELECT EXISTS (
          SELECT 1 FROM pg_stat_activity
          WHERE datname=current_database() AND pg_backend_pid()=ANY(pg_blocking_pids(pid))
        ) AS blocked
      `);
      if (state.rows[0].blocked) {
        awaitingAccountLock = true;
        break;
      }
      await delay(20);
    }
    expect(awaitingAccountLock).toBe(true);
    await client.query("COMMIT");
  } finally {
    await client.query("ROLLBACK");
    await correction;
  }

  expect((await correction)?.status).toBe(401);
  expect((await profile(cookie)).status).toBe(401);
  const stored = await client.query('SELECT name FROM auth."user" WHERE email=$1', [email]);
  expect(stored.rows[0].name).toBe("Original name");
}, 15_000);

function staffProof(cookie: string, extra?: HeadersInit) {
  const headers = new Headers(extra);
  headers.set("Cookie", cookie);
  headers.set("X-Program-Auth-Service", "2".repeat(64));
  return verifySession(new Request(origin + "/api/internal/session", { method: "POST", headers }));
}

function sessionCookieFrom(response: Response) {
  const header = response.headers.get("set-cookie") ?? "";
  expect(header).toMatch(/^__Host-program-session=/);
  const attributes = header.split(";").slice(1).map((attribute) => attribute.trim());
  expect(attributes).toEqual(expect.arrayContaining(["Path=/", "Secure", "HttpOnly", "SameSite=Lax"]));
  expect(attributes.some((attribute) => attribute.startsWith("Domain="))).toBe(false);
  return header.split(";")[0];
}

function otpFrom(uri: string) {
  const secret = new URL(uri).searchParams.get("secret");
  if (!secret) throw new Error("Synthetic enrollment URI has no secret.");
  return createOTP(base32.decode(secret));
}

test.skipIf(!database)("binds staff TOTP and step-up to replacement sessions and denies replay", async () => {
  await client.query("DELETE FROM auth.rate_budget");
  const email = "staff-mfa@identity.test";
  const password = "isolated staff passphrase";
  expect((await post("register", { email, password, name: "Staff assurance" })).status).toBe(202);
  expect((await post("verify", { token: tokenFrom(email, "verify") })).status).toBe(200);
  const initial = await signIn(email, password);
  const ordinaryProof = await (await staffProof(initial)).json();
  expect(ordinaryProof).toMatchObject({ passwordVerifiedAt: null, mfaVerifiedAt: null });
  expect((await post("staff-enroll", { password }, initial, { "X-Role": "owner" })).status).toBe(401);
  expect((await post("staff-enroll", { password }, initial, { Origin: "https://untrusted.test" })).status).toBe(403);
  await client.query("INSERT INTO auth.staff_factor (account_id) VALUES ($1)", [ordinaryProof.accountId]);

  const enrollment = await post("staff-enroll", { password }, initial);
  expect(enrollment.status).toBe(200);
  expect(enrollment.headers.get("cache-control")).toBe("private, no-store");
  expect(enrollment.headers.get("referrer-policy")).toBe("no-referrer");
  const { totpURI } = await enrollment.json();
  expect(enrollment.headers.has("set-cookie")).toBe(false);
  const otp = otpFrom(totpURI);
  const code = await otp.totp();
  const otherSession = await signIn(email, password);
  expect((await post("staff-confirm", { password, code }, otherSession)).status).toBe(401);
  await client.query("UPDATE auth.staff_factor SET pending_until=now()-interval '1 second' WHERE account_id=$1",
    [ordinaryProof.accountId]);
  expect((await post("staff-confirm", { password, code }, initial)).status).toBe(401);
  const again = await post("staff-enroll", { password }, initial);
  expect(again.status).toBe(200);
  const { totpURI: setup } = await again.json();
  const secondSecret = otpFrom(setup);
  const step = Math.floor(Date.now() / 30_000);
  const confirmationCode = await secondSecret.hotp(step);
  const confirmed = await post("staff-confirm", { password, code: confirmationCode }, initial);
  expect(confirmed.status).toBe(200);
  const { recoveryCodes } = await confirmed.json();
  expect(recoveryCodes).toHaveLength(10);
  expect(new Set(recoveryCodes).size).toBe(10);
  const enrolled = sessionCookieFrom(confirmed);
  expect((await staffProof(initial)).status).toBe(401);
  expect((await staffProof(otherSession)).status).toBe(401);
  const proof = await (await staffProof(enrolled, { "X-Role": "administrator" })).json();
  expect(proof.accountId).toBe(ordinaryProof.accountId);
  expect(proof.sessionId).not.toBe(ordinaryProof.sessionId);
  expect(Number.isFinite(Date.parse(proof.passwordVerifiedAt))).toBe(true);
  expect(Date.parse(proof.mfaVerifiedAt)).toBe(Date.parse(proof.passwordVerifiedAt));
  expect(await (await profile(enrolled)).json()).toEqual({
    accountId: proof.accountId, email, name: "Staff assurance", staffFactor: "verified",
  });

  const stored = (await client.query("SELECT secret,recovery_codes FROM auth.staff_factor WHERE account_id=$1",
    [proof.accountId])).rows[0];
  expect(stored.secret).not.toContain(new URL(setup).searchParams.get("secret"));
  expect(stored.recovery_codes).not.toContain(recoveryCodes[0]);
  const signInAgain = await post("sign-in", { email, password });
  expect(await signInAgain.json()).toEqual({ mfaRequired: true });
  const gated = sessionCookieFrom(signInAgain);
  expect((await staffProof(gated, { "X-Password-Verified-At": new Date().toISOString(), "X-Role": "owner" })).status).toBe(401);
  expect((await profile(gated)).status).toBe(401);
  expect((await post("staff-reauth", { password, code: confirmationCode }, gated)).status).toBe(401);
  const challenge = await client.query(`
    SELECT max("expiresAt") FILTER (WHERE staff_mfa_at IS NULL) AS challenge_expiry
    FROM auth.session WHERE "userId"=$1
  `, [proof.accountId]);
  expect(challenge.rows[0].challenge_expiry.getTime() - Date.now()).toBeLessThanOrEqual(600_000);
  const current = await secondSecret.hotp(step + 1);
  // Preserve the replay assertion while isolating it from the succeeding concurrent requests.
  await client.query("UPDATE auth.rate_budget SET expires_at=now()-interval '1 second'");
  const attempts = await Promise.all([
    post("staff-reauth", { password, code: current, trustDevice: true }, gated),
    post("staff-reauth", { password, code: current }, gated),
  ]);
  expect(attempts.map((attempt) => attempt.status).sort()).toEqual([200, 401]);
  const winner = attempts.find((attempt) => attempt.ok)!;
  expect(await winner.json()).toEqual({});
  expect(winner.headers.getSetCookie()).toHaveLength(1);
  const upgraded = sessionCookieFrom(winner);
  expect((await staffProof(gated)).status).toBe(401);
  const verified = await (await staffProof(upgraded)).json();
  expect(verified.sessionId).not.toBe(proof.sessionId);
  expect(Date.parse(verified.expiresAt) - Date.parse(verified.mfaVerifiedAt)).toBeGreaterThan(43_190_000);
  expect(Date.parse(verified.expiresAt) - Date.parse(verified.mfaVerifiedAt)).toBeLessThan(43_210_000);
  await client.query("UPDATE auth.rate_budget SET expires_at=now()-interval '1 second'");
  for (let failure = 0; failure < 5; failure += 1) {
    expect((await post("staff-reauth", { password: "incorrect synthetic password", code: current }, upgraded)).status).toBe(401);
  }
  const limited = await post("staff-reauth", { password, code: current }, upgraded);
  expect(limited.status).toBe(429);
  expect(limited.headers.get("Retry-After")).toBe("900");
  await client.query('UPDATE auth.session SET "expiresAt"=now()-interval \'1 second\' WHERE id=$1',
    [verified.sessionId]);
  expect((await staffProof(upgraded)).status).toBe(401);
}, 15_000);

test.skipIf(!database)("consumes recovery once and allows only password-backed factor replacement", async () => {
  await client.query("DELETE FROM auth.rate_budget");
  const email = "staff-recovery@identity.test";
  const password = "synthetic factor recovery passphrase";
  const nextPassword = "synthetic replacement passphrase";
  expect((await post("register", { email, password, name: "Staff recovery" })).status).toBe(202);
  expect((await post("verify", { token: tokenFrom(email, "verify") })).status).toBe(200);
  const initial = await signIn(email, password);
  const { accountId } = await (await staffProof(initial)).json();
  await client.query("INSERT INTO auth.staff_factor (account_id) VALUES ($1)", [accountId]);
  const { totpURI } = await (await post("staff-enroll", { password }, initial)).json();
  const confirmed = await post("staff-confirm", { password, code: await otpFrom(totpURI).totp() }, initial);
  const staff = sessionCookieFrom(confirmed);
  const { recoveryCodes } = await confirmed.json();

  expect((await post("request-reset", { email })).status).toBe(202);
  expect((await post("reset", { token: tokenFrom(email, "reset"), password: nextPassword })).status).toBe(200);
  expect((await staffProof(staff)).status).toBe(401);
  const passwordOnly = await post("sign-in", { email, password: nextPassword });
  expect(await passwordOnly.json()).toEqual({ mfaRequired: true });
  const pending = sessionCookieFrom(passwordOnly);
  expect((await post("staff-enroll", { password: nextPassword }, pending)).status).toBe(401);
  const other = sessionCookieFrom(await post("sign-in", { email, password: nextPassword }));
  const attempts = await Promise.all([pending, other].map((cookie) =>
    post("staff-recover", { password: nextPassword, code: recoveryCodes[0] }, cookie)));
  expect(attempts.map((attempt) => attempt.status).sort()).toEqual([200, 401]);
  const recovered = attempts.find((attempt) => attempt.ok)!;
  expect(await recovered.json()).toEqual({ recoveryOnly: true });
  expect(recovered.headers.get("set-cookie")).toContain("Max-Age=600");
  const restricted = sessionCookieFrom(recovered);
  expect((await profile(restricted)).status).toBe(401);
  expect((await staffProof(restricted)).status).toBe(401);
  expect((await post("rename", { name: "Attempted profile edit" }, restricted)).status).toBe(401);
  expect((await post("staff-reauth", { password: nextPassword, code: await otpFrom(totpURI).totp() }, restricted)).status).toBe(401);
  const recoverySignIn = await post("sign-in", { email, password: nextPassword });
  expect(await recoverySignIn.json()).toEqual({ recoveryRequired: true });
  const replacement = sessionCookieFrom(recoverySignIn);
  expect((await staffProof(replacement)).status).toBe(401);
  expect((await post("staff-recover", { password: nextPassword, code: recoveryCodes[0] }, replacement)).status).toBe(401);
  expect((await post("staff-enroll", { password: nextPassword }, replacement)).status).toBe(401);

  // Advance the failure window before exercising successful recovery and factor replacement.
  await client.query("UPDATE auth.rate_budget SET expires_at=now()-interval '1 second'");
  const replacementSetup = await post("staff-enroll", { password: nextPassword }, restricted);
  expect(replacementSetup.status).toBe(200);
  const { totpURI: newFactor } = await replacementSetup.json();
  const finalized = await post("staff-confirm", { password: nextPassword, code: await otpFrom(newFactor).totp() }, restricted);
  expect(finalized.status).toBe(200);
  const newStaffCookie = sessionCookieFrom(finalized);
  const newProof = await (await staffProof(newStaffCookie)).json();
  expect(newProof.accountId).toBe(accountId);
  expect(newProof.mfaVerifiedAt).toBeTruthy();
  expect((await staffProof(restricted)).status).toBe(401);
  expect((await post("staff-recover", { password: nextPassword, code: recoveryCodes[1] }, newStaffCookie)).status).toBe(401);
  await client.query('UPDATE auth."user" SET active=false WHERE id=$1', [accountId]);
  expect((await staffProof(newStaffCookie)).status).toBe(401);
}, 15_000);
