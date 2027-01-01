type Destination = "/" | "/account" | "/workspace" | "/staff";

const labels: Record<Destination, string> = {
  "/": "Home",
  "/account": "Account",
  "/workspace": "Workspace",
  "/staff": "Staff security",
};

export function Navigation({ current, destinations }: {
  current: Destination;
  destinations: readonly Destination[];
}) {
  return (
    <>
      <a href="#main-content" className="skip-link">Skip to main content</a>
      <header className="border-b border-slate-300 bg-white">
        <nav aria-label="Main navigation" className="mx-auto max-w-4xl px-4 py-2 sm:px-10">
          <ul className="flex flex-wrap gap-x-2 gap-y-1">
            {destinations.map((destination) => (
              <li key={destination}>
                <a
                  href={destination}
                  aria-current={destination === current ? "page" : undefined}
                  className="navigation-link inline-flex min-h-11 items-center rounded px-3 py-2 text-sm font-medium underline-offset-4 hover:underline aria-[current=page]:bg-emerald-100 aria-[current=page]:text-emerald-950 aria-[current=page]:underline"
                >
                  {labels[destination]}
                </a>
              </li>
            ))}
          </ul>
        </nav>
      </header>
    </>
  );
}
