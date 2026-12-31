import { argon2, randomBytes, timingSafeEqual } from "node:crypto";
import { promisify } from "node:util";

import { betterAuth } from "better-auth";
import { Pool } from "pg";

import { localAuthEnabled, localOrigin, sessionCookie } from "./session-boundary";

const hashPrefix = "$argon2id$v=19$m=19456,t=2,p=1$";

function derivePassword(password: string, nonce: Buffer) {
  return promisify(argon2)("argon2id", {
    message: password, nonce, memory: 19456, passes: 2, parallelism: 1, tagLength: 32,
  });
}

export async function hashPassword(password: string) {
  const salt = randomBytes(16);
  const digest = await derivePassword(password, salt);
  return hashPrefix + salt.toString("base64").replace(/=+$/, "") + "$" +
    digest.toString("base64").replace(/=+$/, "");
}

export async function verifyPassword({ hash, password }: { hash: string; password: string }) {
  if (!hash.startsWith(hashPrefix) || [...password].length > 128) return false;
  const [salt, digest, extra] = hash.slice(hashPrefix.length).split("$");
  if (extra !== undefined || !/^[A-Za-z0-9+/]{22}$/.test(salt) || !/^[A-Za-z0-9+/]{43}$/.test(digest)) {
    return false;
  }
  const actual = await derivePassword(password, Buffer.from(salt, "base64"));
  return timingSafeEqual(actual, Buffer.from(digest, "base64"));
}

function createAuth() {
  const origin = localOrigin(process.env.PROGRAM_PLATFORM_WEB_ORIGIN, true);
  const connectionString = process.env.PROGRAM_PLATFORM_AUTH_DATABASE_URL;
  const secret = process.env.BETTER_AUTH_SECRET;
  if (!connectionString || !secret || !/^[a-f0-9]{64}$/i.test(secret)) {
    throw new Error("Local authentication runtime settings are incomplete.");
  }
  const databaseUrl = new URL(connectionString);
  if (databaseUrl.protocol !== "postgresql:" || databaseUrl.hostname !== "127.0.0.1" ||
      !databaseUrl.username || !databaseUrl.port || databaseUrl.pathname.length < 2 ||
      databaseUrl.search || databaseUrl.hash) {
    throw new Error("Use a local PostgreSQL URL for authentication verification.");
  }
  // Node-postgres also emits idle connection errors when PostgreSQL stops.
  const database = new Pool({
    connectionString,
    options: "-c search_path=auth",
    max: 4,
    connectionTimeoutMillis: 2000,
    statement_timeout: 2000,
  });

  database.on("error", () => {
    // Pending verification requests fail closed without logging connection details.
  });

  const auth = betterAuth({
    baseURL: origin,
    trustedOrigins: [origin],
    secret,
    database,
    telemetry: { enabled: false },
    logger: { disabled: true },
    advanced: {
      // Set Secure explicitly while preserving the literal __Host- prefix.
      useSecureCookies: false,
      defaultCookieAttributes: { secure: true, httpOnly: true, sameSite: "lax", path: "/" },
      cookies: { session_token: { name: sessionCookie } },
    },
    account: { accountLinking: { enabled: false } },
    user: { additionalFields: { active: { type: "boolean", defaultValue: true, input: false } } },
    emailAndPassword: {
      enabled: true,
      disableSignUp: false,
      requireEmailVerification: true,
      autoSignIn: false,
      minPasswordLength: 15,
      maxPasswordLength: 256,
      password: { hash: hashPassword, verify: verifyPassword },
    },
    rateLimit: { enabled: false }, // The account boundary uses shared PostgreSQL limits.
    session: { expiresIn: 43200, disableSessionRefresh: true, cookieCache: { enabled: false } },
  });
  return { auth, database, secret, origin };
}

let auth: ReturnType<typeof createAuth> | undefined;

export function getAuthRuntime() {
  if (!localAuthEnabled()) throw new Error("Local authentication is disabled.");
  return auth ??= createAuth();
}

export function getAuth() {
  return getAuthRuntime().auth;
}
