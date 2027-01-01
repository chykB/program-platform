// @vitest-environment node

import { afterEach, expect, test, vi } from "vitest";

import { GET } from "../app/api/v1/session/route";

const origin = "https://127.0.0.1:3000";
const url = origin + "/api/v1/session";
const sessionCookie = "__Host-program-session=synthetic";

afterEach(() => {
  vi.unstubAllEnvs();
  vi.unstubAllGlobals();
});

test("forwards only the session cookie and projects the verified identity", async () => {
  vi.stubEnv("PROGRAM_PLATFORM_ENVIRONMENT", "test");
  vi.stubEnv("PROGRAM_PLATFORM_WEB_ORIGIN", origin);
  vi.stubEnv("PROGRAM_PLATFORM_API_ORIGIN", "http://127.0.0.1:8000");
  const correlationId = "8a27a3de-a7b8-42af-8600-908d32b51c8a";
  const fetchBackend = vi.fn(async () => Response.json(
    { accountId: "verified", sessionId: "internal", token: "not-public" },
    { headers: { "X-Correlation-ID": correlationId } },
  ));
  vi.stubGlobal("fetch", fetchBackend);

  const result = await GET(new Request(url, {
    headers: {
      cookie: sessionCookie + "; other=secret",
      "x-user-id": "forged",
      "x-correlation-id": "caller-controlled",
      "x-role": "administrator",
      "x-program-auth-service": "forged",
    },
  }));

  expect(fetchBackend).toHaveBeenCalledExactlyOnceWith("http://127.0.0.1:8000/api/v1/session",
    expect.objectContaining({ headers: { cookie: sessionCookie }, redirect: "error", cache: "no-store" }));
  expect(result.headers.get("x-correlation-id")).toBe(correlationId);
  expect(result.headers.get("cache-control")).toBe("private, no-store");
  expect(await result.json()).toEqual({ accountId: "verified" });
});

test("rejects hosted mode, cross-origin requests and duplicate cookies before forwarding", async () => {
  vi.stubEnv("PROGRAM_PLATFORM_WEB_ORIGIN", origin);
  const fetchBackend = vi.fn();
  vi.stubGlobal("fetch", fetchBackend);

  vi.stubEnv("PROGRAM_PLATFORM_ENVIRONMENT", "staging");
  expect((await GET(new Request(url))).status).toBe(404);

  vi.stubEnv("PROGRAM_PLATFORM_ENVIRONMENT", "test");
  expect((await GET(new Request(url, { headers: { origin: "https://other.example.test" } }))).status).toBe(403);
  expect((await GET(new Request(url, {
    headers: { cookie: sessionCookie + "; " + sessionCookie },
  }))).status).toBe(401);
  expect(fetchBackend).not.toHaveBeenCalled();
});

test("keeps upstream failure details and malformed correlation IDs private", async () => {
  vi.stubEnv("PROGRAM_PLATFORM_ENVIRONMENT", "test");
  vi.stubEnv("PROGRAM_PLATFORM_WEB_ORIGIN", origin);
  vi.stubEnv("PROGRAM_PLATFORM_API_ORIGIN", "http://127.0.0.1:8000");
  vi.stubGlobal("fetch", vi.fn(async () => Response.json(
    { detail: "synthetic upstream secret" },
    { status: 503, headers: { "X-Correlation-ID": "synthetic-unsafe-id" } },
  )));

  const result = await GET(new Request(url, { headers: { cookie: sessionCookie } }));
  expect(result.status).toBe(503);
  expect(result.headers.get("x-correlation-id")).toBeNull();
  expect(await result.text()).toBe("");
});
