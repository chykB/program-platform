// @vitest-environment node

import { Buffer } from "node:buffer";
import { expect, test, vi } from "vitest";

import { fetchWithPreviewAccess } from "../preview-access";

const fixtureCredential = "test-owner:example-only:password";
const validHeader = `Basic ${Buffer.from(fixtureCredential).toString("base64")}`;

function request(path: string, authorization?: string) {
  return new Request(new URL(path, "https://preview.example.test"), {
    headers: authorization ? { Authorization: authorization } : undefined,
  });
}

test.each([
  ["/", undefined],
  ["/_next/static/example.css?asset=1", validHeader],
])("redirects plain HTTP for %s without checking credentials", async (path, header) => {
  const insecureRequest = new Request(`http://preview.example.test${path}`, {
    headers: {
      "X-Forwarded-Proto": "https",
      ...(header ? { Authorization: header } : {}),
    },
  });
  const readHeader = vi.spyOn(insecureRequest.headers, "get");
  const fetchNext = vi.fn(async () => new Response("unexpected Next.js response"));
  const response = await fetchWithPreviewAccess(insecureRequest, fixtureCredential, fetchNext);

  expect(response.status).toBe(307);
  expect(response.headers.get("Location")).toBe(`https://preview.example.test${path}`);
  expect(response.headers.has("WWW-Authenticate")).toBe(false);
  expect(response.headers.get("Cache-Control")).toBe("private, no-store");
  expect(readHeader).not.toHaveBeenCalled();
  expect(fetchNext).not.toHaveBeenCalled();
});

test.each([
  [undefined, validHeader],
  ["", validHeader],
  ["test-owner", validHeader],
  ["test-owner:", validHeader],
  [fixtureCredential, undefined],
  [fixtureCredential, "Bearer example"],
  [fixtureCredential, "Basic #malformed"],
  [fixtureCredential, `Basic ${Buffer.from("test-owner:wrong").toString("base64")}`],
])("denies invalid preview credentials without invoking Next.js (%#)", async (credential, header) => {
  const fetchNext = vi.fn();
  const response = await fetchWithPreviewAccess(
    request("/", header),
    credential,
    fetchNext,
  );

  expect(response.status).toBe(401);
  expect(response.headers.get("WWW-Authenticate")).toMatch(/^Basic /);
  expect(response.headers.get("Cache-Control")).toBe("private, no-store");
  expect(fetchNext).not.toHaveBeenCalled();
});

test.each([
  ["/", 200],
  ["/_next/static/example.css", 200],
  ["/missing", 404],
])("preserves the response for %s and prevents shared caching", async (path, status) => {
  const fetchNext = vi.fn(async (forwarded: Request) => {
    expect(forwarded.headers.has("Authorization")).toBe(false);
    expect(new URL(forwarded.url).pathname).toBe(path);
    return new Response("response", {
      status,
      headers: { "Cache-Control": "public, max-age=3600" },
    });
  });
  const response = await fetchWithPreviewAccess(
    request(path, validHeader),
    fixtureCredential,
    fetchNext,
  );

  expect(response.status).toBe(status);
  await expect(response.text()).resolves.toBe("response");
  expect(response.headers.get("Cache-Control")).toBe("private, no-store");
  expect(response.headers.get("CDN-Cache-Control")).toBe("no-store");
  expect(response.headers.get("Cloudflare-CDN-Cache-Control")).toBe("no-store");
  expect(fetchNext).toHaveBeenCalledOnce();
});
