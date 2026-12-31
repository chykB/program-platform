"use client";

import { useEffect, useState, type FormEvent } from "react";

const basicActions = {
  "sign-in": "Sign in",
  register: "Create account",
  resend: "Resend verification",
  "request-reset": "Request password reset",
};
const profileActions = {
  rename: "Update name",
  "change-email": "Change email address",
  "revoke-others": "Sign out other sessions",
  "sign-out": "Sign out",
};
const confirmations = {
  verify: "Confirm email address",
  reset: "Set new password",
  "change-email": "Confirm new email address",
};
const fieldStyle = "block w-full rounded border border-slate-400 bg-white px-3 py-2";
type Profile = { name: string; email: string };
type Confirmation = { action: keyof typeof confirmations; token: string };

export function AccountForm() {
  const [profile, setProfile] = useState<Profile | null>(null);
  const [action, setAction] = useState("sign-in");
  const [confirmation, setConfirmation] = useState<Confirmation | null>(null);
  const [status, setStatus] = useState("");
  const [pending, setPending] = useState(false);

  async function loadProfile() {
    const result = await fetch("/api/v1/account", { cache: "no-store" });
    if (result.status === 401) return null;
    if (!result.ok) throw new Error("Account unavailable.");
    return await result.json() as Profile;
  }

  useEffect(() => {
    const fragment = new URLSearchParams(window.location.hash.slice(1));
    const kind = fragment.get("action");
    const token = fragment.get("token");
    let mounted = true;
    if (kind && token && /^[A-Za-z0-9_-]{43}$/.test(token) &&
        (kind === "verify" || kind === "reset" || kind === "change-email")) {
      // Defer fragment consumption until the active mount, including React's dev remount.
      queueMicrotask(() => {
        if (mounted) {
          setConfirmation({ action: kind, token });
          window.history.replaceState(null, "", window.location.pathname);
        }
      });
    }
    void loadProfile().then((current) => {
      if (mounted) {
        setProfile(current);
        if (current) setAction("rename");
      }
    }).catch(() => {
      if (mounted) setStatus("The account service is unavailable.");
    });
    return () => { mounted = false; };
  }, []);

  async function submit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setPending(true);
    setStatus("");
    const form = event.currentTarget;
    const values = Object.fromEntries(new FormData(form));
    const selected = confirmation?.action ?? action;
    const operation = confirmation && selected === "change-email" ? "confirm-email-change" : selected;
    try {
      const result = await fetch("/api/v1/account", {
        method: "POST",
        headers: { "Content-Type": "application/json", "X-Program-Account": "1" },
        body: JSON.stringify({ ...values, action: operation, token: confirmation?.token }),
      });
      if (result.status === 429) {
        setStatus("Too many attempts. Try again in 15 minutes.");
      } else if (result.status === 503) {
        setStatus("The account service is unavailable.");
      } else if (!result.ok) {
        setStatus(confirmation ? "This link is invalid or expired." : "The request could not be completed.");
      } else if (result.status === 202) {
        setStatus("If the request is eligible, a confirmation link will be sent to the corresponding address.");
      } else {
        if (confirmation) setConfirmation(null);
        if (operation === "sign-in" || operation === "sign-out" || operation === "rename" || confirmation) {
          const current = await loadProfile();
          setProfile(current);
          setAction(current ? "rename" : "sign-in");
        }
        setStatus(confirmation ? "Confirmed. Sign in to continue." : "Account updated.");
      }
    } catch {
      setStatus("The account service is unavailable.");
    } finally {
      const password = form.elements.namedItem("password");
      if (password instanceof HTMLInputElement) password.value = "";
      setPending(false);
    }
  }

  const actions = profile ? profileActions : basicActions;
  const needsName = !confirmation && (action === "register" || action === "rename");
  const needsEmail = !confirmation && (action === "change-email" || !profile);
  const needsPassword = confirmation?.action === "reset" ||
    (!confirmation && ["register", "sign-in", "change-email"].includes(action));
  const newPassword = confirmation?.action === "reset" || action === "register";

  return (
    <form onSubmit={submit} className="space-y-4">
      {!confirmation && (
        <>
          {profile && <p>{profile.email}</p>}
          <label className="block">Action
            <select className={fieldStyle} value={action} onChange={(event) => setAction(event.target.value)}>
              {Object.entries(actions).map(([key, label]) => <option key={key} value={key}>{label}</option>)}
            </select>
          </label>
        </>
      )}
      {needsName && (
        <label className="block">Name
          <input key={action} name="name" className={fieldStyle} defaultValue={profile?.name} autoComplete="name" required maxLength={120} />
        </label>
      )}
      {needsEmail && (
        <label className="block">Email address
          <input name="email" type="email" className={fieldStyle} autoComplete="email" required maxLength={254} />
        </label>
      )}
      {needsPassword && (
        <label className="block">Password
          <input name="password" type="password" className={fieldStyle} required maxLength={256}
            autoComplete={newPassword ? "new-password" : "current-password"} />
        </label>
      )}
      <button className="rounded bg-emerald-800 px-4 py-2 font-medium text-white disabled:opacity-60" disabled={pending}>
        {confirmation ? confirmations[confirmation.action] : (actions as Record<string, string>)[action]}
      </button>
      <p role="status" aria-live="polite">{status}</p>
    </form>
  );
}
