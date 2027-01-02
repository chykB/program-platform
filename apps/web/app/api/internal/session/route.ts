import { timingSafeEqual } from "node:crypto";

import { authNoStore, localAuthEnabled, readCookie } from "../../../../lib/session-boundary";

export const runtime = "nodejs";

function authorized(headers: Headers) {
  const expected = process.env.PROGRAM_PLATFORM_AUTH_SERVICE_SECRET;
  const supplied = headers.get("x-program-auth-service");
  if (!expected || !supplied || !/^[a-f0-9]{64}$/i.test(expected) ||
      !/^[a-f0-9]{64}$/i.test(supplied) || headers.has("origin")) return false;
  return timingSafeEqual(Buffer.from(supplied), Buffer.from(expected));
}

export async function POST(request: Request) {
  if (!localAuthEnabled() || !authorized(request.headers)) {
    return new Response(null, { status: 404, headers: authNoStore });
  }
  const cookie = readCookie(request.headers);
  if (!cookie) return new Response(null, { status: 401, headers: authNoStore });

  try {
    const { getAuthRuntime } = await import("../../../../lib/auth");
    const { sessionState } = await import("../../../../lib/staff-auth");
    const runtime = getAuthRuntime();
    const result = await runtime.auth.api.getSession({ headers: new Headers({ cookie }) });
    if (!result?.user.active || !result.user.emailVerified) {
      return new Response(null, { status: 401, headers: authNoStore });
    }
    const state = await sessionState(runtime.database, result.session.id, result.user.id);
    if (!state || state.restricted) return new Response(null, { status: 401, headers: authNoStore });
    return Response.json({
      accountId: result.user.id,
      sessionId: result.session.id,
      expiresAt: result.session.expiresAt,
      active: result.user.active,
      emailVerified: result.user.emailVerified,
      passwordVerifiedAt: state.password_verified_at,
      mfaVerifiedAt: state.mfa_verified_at,
    }, { headers: authNoStore });
  } catch {
    return new Response(null, { status: 503, headers: authNoStore });
  }
}
