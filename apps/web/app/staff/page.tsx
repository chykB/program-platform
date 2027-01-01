import type { Metadata } from "next";
import { notFound } from "next/navigation";

import { requireWorkspaceAccess } from "../../lib/workspace-access";
import { Navigation } from "../navigation";

export const metadata: Metadata = { title: "Staff security | Program Platform" };
export const dynamic = "force-dynamic";

export default async function StaffPage() {
  const access = await requireWorkspaceAccess();
  if (!access.staffSecurity) notFound();

  return (
    <>
      <Navigation current="/staff" destinations={["/", "/account", "/workspace", "/staff"]} />
      <main id="main-content" tabIndex={-1} className="mx-auto max-w-4xl px-6 py-12 sm:px-10">
        <h1 className="text-3xl font-semibold">Staff security</h1>
        <p className="mt-4 text-slate-700">Visit Account to manage your own authenticator and sign-in.</p>
      </main>
    </>
  );
}
