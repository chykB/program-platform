export const sessionCookie = "__Host-program-session";

export function localAuthEnabled() {
  const environment = process.env.PROGRAM_PLATFORM_ENVIRONMENT;
  return environment === "development" || environment === "test";
}

export function localOrigin(value: string | undefined, httpsOnly = false) {
  if (!value) throw new Error("Local authentication origin is missing.");
  const url = new URL(value);
  if (url.hostname !== "127.0.0.1" || url.origin !== value ||
      (url.protocol !== "https:" && (httpsOnly || url.protocol !== "http:"))) {
    throw new Error("Local authentication requires a configured loopback origin.");
  }
  return url.origin;
}

export const authNoStore = { "Cache-Control": "private, no-store" };

export function readCookie(headers: Headers): string | null {
  const values = (headers.get("cookie") ?? "").split(";")
    .map((part) => part.trim())
    .filter((part) => part.startsWith(sessionCookie + "="));
  if (values.length !== 1 || !/^[\w.%+/=-]{1,1000}$/.test(values[0].slice(sessionCookie.length + 1))) {
    return null;
  }
  return values[0];
}
