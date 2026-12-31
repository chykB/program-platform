import { Buffer } from "node:buffer";
import { createHash, timingSafeEqual } from "node:crypto";

const noStore = {
  "Cache-Control": "private, no-store",
  "CDN-Cache-Control": "no-store",
  "Cloudflare-CDN-Cache-Control": "no-store",
};

export async function fetchWithPreviewAccess(
  request: Request,
  credential: string | undefined,
  fetchNext: (request: Request) => Promise<Response>,
): Promise<Response> {
  const url = new URL(request.url);
  if (url.protocol === "http:") {
    url.protocol = "https:";
    return new Response(null, {
      status: 307,
      headers: { ...noStore, Location: url.href },
    });
  }

  const supplied = /^Basic +([A-Za-z0-9+/]+={0,2})$/i.exec(
    request.headers.get("Authorization") ?? "",
  );
  const separator = typeof credential === "string" ? credential.indexOf(":") : -1;

  if (credential && separator > 0 && separator < credential.length - 1 && supplied) {
    // Hash both tokens to the same length before comparing them.
    const expected = Buffer.from(credential, "utf8").toString("base64");
    const expectedDigest = createHash("sha256").update(expected).digest();
    const suppliedDigest = createHash("sha256").update(supplied[1]).digest();

    if (timingSafeEqual(expectedDigest, suppliedDigest)) {
      const headers = new Headers(request.headers);
      headers.delete("Authorization");
      const response = await fetchNext(new Request(request, { headers }));
      const protectedResponse = new Response(response.body, response);
      for (const [name, value] of Object.entries(noStore)) {
        protectedResponse.headers.set(name, value);
      }
      return protectedResponse;
    }
  }

  return new Response(null, {
    status: 401,
    headers: {
      ...noStore,
      "WWW-Authenticate": 'Basic realm="Program Platform preview", charset="UTF-8"',
    },
  });
}
