// @vitest-environment node

import { Client } from "pg";
import { afterAll, beforeAll, expect, test, vi } from "vitest";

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

  const ownerAction = await post("grant-role", forgedTarget, aliceCookie, forgedHeaders);
  expect(ownerAction.status).toBe(400);
  expect((await post("revoke-others", forgedTarget, aliceCookie, forgedHeaders)).status).toBe(200);
  expect(await (await profile(bobOtherSession)).json()).toEqual(bobProfile);
}, 15_000);
