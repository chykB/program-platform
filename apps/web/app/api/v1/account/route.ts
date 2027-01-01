import { authNoStore, localAuthEnabled, localOrigin } from "../../../../lib/session-boundary";

export const runtime = "nodejs";
const responseHeaders = { ...authNoStore, "Referrer-Policy": "no-referrer" };
const mutations = new Set([
  "register", "resend", "verify", "sign-in", "sign-out", "request-reset", "reset",
  "rename", "change-email", "confirm-email-change", "revoke-others",
  "staff-enroll", "staff-confirm", "staff-reauth", "staff-recover",
]);

async function readBody(request: Request) {
  const reader = request.body?.getReader();
  if (!reader) return null;
  const decoder = new TextDecoder("utf-8", { fatal: true });
  let data = "";
  let bytes = 0;
  try {
    while (true) {
      const chunk = await reader.read();
      if (chunk.done) break;
      bytes += chunk.value.length;
      if (bytes > 4096) {
        await reader.cancel();
        return null;
      }
      data += decoder.decode(chunk.value, { stream: true });
    }
    const parsed: unknown = JSON.parse(data + decoder.decode());
    return parsed && typeof parsed === "object" && !Array.isArray(parsed)
      ? parsed as Record<string, unknown> : null;
  } catch {
    return null;
  } finally {
    reader.releaseLock();
  }
}

export async function GET(request: Request) {
  if (!localAuthEnabled()) return new Response(null, { status: 404, headers: responseHeaders });
  try {
    const origin = request.headers.get("origin");
    if (origin && origin !== localOrigin(process.env.PROGRAM_PLATFORM_WEB_ORIGIN, true)) {
      return new Response(null, { status: 403, headers: responseHeaders });
    }
    const { getProfile } = await import("../../../../lib/account-lifecycle");
    return await getProfile(request.headers);
  } catch {
    return new Response(null, { status: 503, headers: responseHeaders });
  }
}

export async function POST(request: Request) {
  if (!localAuthEnabled()) return new Response(null, { status: 404, headers: responseHeaders });
  try {
    const origin = localOrigin(process.env.PROGRAM_PLATFORM_WEB_ORIGIN, true);
    const contentType = request.headers.get("content-type")?.split(";")[0].trim().toLowerCase();
    const site = request.headers.get("sec-fetch-site");
    if (request.headers.get("origin") !== origin ||
        (site !== null && site !== "same-origin") ||
        request.headers.get("x-program-account") !== "1" || contentType !== "application/json") {
      return new Response(null, { status: 403, headers: responseHeaders });
    }
    const body = await readBody(request);
    if (!body || typeof body.action !== "string" || !mutations.has(body.action)) {
      return new Response(null, { status: 400, headers: responseHeaders });
    }
    const { accountMutation } = await import("../../../../lib/account-lifecycle");
    return await accountMutation(body.action, request.headers, body);
  } catch {
    // Do not log body, parameters, SDK errors, or database connection details.
    return new Response(null, { status: 503, headers: responseHeaders });
  }
}
