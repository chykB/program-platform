import type { Metadata } from "next";
import { notFound } from "next/navigation";

import { localAuthEnabled } from "../../lib/session-boundary";
import { Navigation } from "../navigation";
import { AccountForm } from "./account-form";

export const metadata: Metadata = { title: "Account | Program Platform" };
export const dynamic = "force-dynamic";

export default function AccountPage() {
  if (!localAuthEnabled()) notFound();
  return (
    <>
      <Navigation current="/account" destinations={["/", "/account"]} />
      <main id="main-content" tabIndex={-1} className="mx-auto max-w-lg px-6 py-12">
        <h1 className="mb-6 text-3xl font-semibold">Account</h1>
        <AccountForm />
      </main>
    </>
  );
}
