import type { Metadata } from "next";

import { requireWorkspaceAccess } from "../../lib/workspace-access";
import { Navigation } from "../navigation";

export const metadata: Metadata = { title: "Workspace | Program Platform" };
export const dynamic = "force-dynamic";

export default async function WorkspacePage() {
  const access = await requireWorkspaceAccess();
  return (
    <>
      <Navigation current="/workspace" destinations={
        access.staffSecurity ? ["/", "/account", "/workspace", "/staff"] : ["/", "/account", "/workspace"]
      } />
      <main id="main-content" tabIndex={-1} className="mx-auto max-w-4xl px-6 py-12 sm:px-10">
        <h1 className="text-3xl font-semibold">Your workspace</h1>
        <p className="mt-4 text-slate-700">Visit Account to update your profile or manage your sign-in.</p>
      </main>
    </>
  );
}
