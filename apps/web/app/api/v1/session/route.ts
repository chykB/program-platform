import type { SessionIdentity } from "../../../../lib/api-types.generated";
import { authNoStore, localAuthEnabled, localOrigin, readCookie } from "../../../../lib/session-boundary";

export const runtime = "nodejs";

export async function GET(request: Request) {
  if (!localAuthEnabled()) return new Response(null, { status: 404, headers: authNoStore });
  const headers = new Headers(authNoStore);
  try {
    const browserOrigin = localOrigin(process.env.PROGRAM_PLATFORM_WEB_ORIGIN, true);
    const origin = request.headers.get("origin");
    if (origin && origin !== browserOrigin) {
      return new Response(null, { status: 403, headers: authNoStore });
    }
    const cookie = readCookie(request.headers);
    if (!cookie) return new Response(null, { status: 401, headers: authNoStore });

    const backend = localOrigin(process.env.PROGRAM_PLATFORM_API_ORIGIN);
    const result = await fetch(backend + "/api/v1/session", {
      headers: { cookie },
      redirect: "error",
      cache: "no-store",
      signal: AbortSignal.timeout(4000),
    });
    const correlation = result.headers.get("x-correlation-id");
    if (correlation && /^[0-9a-f]{8}-[0-9a-f]{4}-4[0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}$/.test(correlation)) {
      headers.set("X-Correlation-ID", correlation);
    }
    if (result.status === 401 || result.status === 403) {
      return new Response(null, { status: result.status, headers });
    }
    if (result.status !== 200 || !result.headers.get("content-type")?.startsWith("application/json")) {
      return new Response(null, { status: 503, headers });
    }

    const data: unknown = await result.json();
    if (typeof data === "object" && data !== null &&
        "accountId" in data && typeof data.accountId === "string" &&
        data.accountId.length > 0 && data.accountId.length <= 128) {
      const identity: SessionIdentity = { accountId: data.accountId };
      return Response.json(identity, { headers });
    }
  } catch {
    // Treat a failed or invalid upstream response as unavailable.
  }
  return new Response(null, { status: 503, headers });
}
