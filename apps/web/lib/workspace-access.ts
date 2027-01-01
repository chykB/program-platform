import { headers } from "next/headers";
import { notFound, redirect } from "next/navigation";

import type { WorkspaceAccess } from "./api-types.generated";
import { localAuthEnabled, localOrigin, readCookie } from "./session-boundary";

export async function requireWorkspaceAccess(): Promise<WorkspaceAccess> {
  if (!localAuthEnabled()) notFound();
  const cookie = readCookie(await headers());
  if (!cookie) redirect("/account");

  let response: Response;
  try {
    const backend = localOrigin(process.env.PROGRAM_PLATFORM_API_ORIGIN);
    response = await fetch(backend + "/api/v1/workspace", {
      headers: { cookie },
      redirect: "error",
      cache: "no-store",
      signal: AbortSignal.timeout(4000),
    });
  } catch {
    notFound();
  }

  if (response.status === 401) redirect("/account");
  if (response.status !== 200 || response.headers.get("content-type")?.split(";")[0] !== "application/json") {
    notFound();
  }
  const access: unknown = await response.json().catch(() => null);
  if (typeof access !== "object" || access === null || !("staffSecurity" in access) ||
      typeof access.staffSecurity !== "boolean") {
    notFound();
  }
  return { staffSecurity: access.staffSecurity };
}
