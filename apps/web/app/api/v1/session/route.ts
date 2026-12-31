import { authNoStore, localAuthEnabled, localOrigin, readCookie } from "../../../../lib/session-boundary";

export const runtime = "nodejs";

export async function GET(request: Request) {
  if (!localAuthEnabled()) return new Response(null, { status: 404, headers: authNoStore });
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
    if (result.status === 401 || result.status === 403) {
      return new Response(null, { status: result.status, headers: authNoStore });
    }
    if (result.status !== 200 || !result.headers.get("content-type")?.startsWith("application/json")) {
      return new Response(null, { status: 503, headers: authNoStore });
    }

    const data: unknown = await result.json();
    if (typeof data === "object" && data !== null &&
        "accountId" in data && typeof data.accountId === "string" &&
        data.accountId.length > 0 && data.accountId.length <= 128) {
      return Response.json({ accountId: data.accountId }, { headers: authNoStore });
    }
  } catch {
    // Treat a failed or invalid upstream response as unavailable.
  }
  return new Response(null, { status: 503, headers: authNoStore });
}
