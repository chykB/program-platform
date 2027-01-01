import { localAuthEnabled } from "../lib/session-boundary";
import { Navigation } from "./navigation";

export default function HomePage() {
  return (
    <>
      <Navigation current="/" destinations={localAuthEnabled() ? ["/", "/account"] : ["/"]} />
      <main id="main-content" tabIndex={-1} className="mx-auto max-w-4xl px-6 py-16 sm:px-10">
        <div className="border-l-4 border-emerald-700 pl-6 sm:pl-8">
          <h1 className="text-4xl font-semibold tracking-tight sm:text-6xl">Program Platform</h1>
          <p className="mt-4 max-w-xl text-base leading-relaxed text-slate-700 sm:text-lg">
            Development preview for the AI Forward Deployed Engineering program.
          </p>
        </div>
      </main>
    </>
  );
}
