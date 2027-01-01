import { cleanup, fireEvent, render, screen, waitFor } from "@testing-library/react";
import { afterEach, expect, test, vi } from "vitest";

import { AccountForm } from "../app/account/account-form";

afterEach(() => {
  cleanup();
  vi.unstubAllGlobals();
  history.replaceState(null, "", "/");
});

test("removes the confirmation fragment and only redeems after the learner submits", async () => {
  const token = "A".repeat(43);
  history.replaceState(null, "", "/account#action=verify&token=" + token);
  const send = vi.fn(async (_path: string, request?: RequestInit) =>
    request?.method === "POST" ? Response.json({}) : new Response(null, { status: 401 }));
  vi.stubGlobal("fetch", send);
  render(<AccountForm />);
  const confirm = await screen.findByRole("button", { name: "Confirm email address" });
  expect(location.hash).toBe("");
  expect(send.mock.calls.every(([, options]) => options?.method !== "POST")).toBe(true);
  fireEvent.click(confirm);
  await waitFor(() => expect(screen.getByRole("status").textContent).toMatch(/Confirmed/));
  const redemption = send.mock.calls.find(([, options]) => options?.method === "POST");
  expect(redemption?.[0]).toBe("/api/v1/account");
  expect(redemption?.[1]?.headers).toMatchObject({ "X-Program-Account": "1" });
  expect(JSON.parse(String(redemption?.[1]?.body))).toEqual({ action: "verify", token });
  expect(sessionStorage.length).toBe(0);
  expect(localStorage.length).toBe(0);
});

test("requires an authenticator challenge before treating a staff sign-in as complete", async () => {
  let authenticated = false;
  const send = vi.fn(async (_path: string, options?: RequestInit) => {
    if (options?.method !== "POST") {
      return authenticated
        ? Response.json({ name: "Synthetic staff", email: "staff@example.test", staffFactor: "verified" })
        : new Response(null, { status: 401 });
    }
    const { action } = JSON.parse(String(options.body));
    if (action === "sign-in") return Response.json({ mfaRequired: true });
    if (action === "staff-reauth") {
      authenticated = true;
      return Response.json({});
    }
    return new Response(null, { status: 400 });
  });
  vi.stubGlobal("fetch", send);
  render(<AccountForm />);
  fireEvent.change(screen.getByLabelText("Email address"), { target: { value: "staff@example.test" } });
  fireEvent.change(screen.getByLabelText("Password"), { target: { value: "synthetic password" } });
  fireEvent.click(screen.getByRole("button", { name: "Sign in" }));
  const verify = await screen.findByRole("button", { name: "Verify authenticator" });
  expect(screen.getByRole("status").textContent).toMatch(/Verify your authenticator/);
  expect(screen.queryByRole("option", { name: "Update name" })).toBeNull();
  expect(screen.queryByRole("link", { name: "Open your workspace" })).toBeNull();
  expect((screen.getByLabelText("Password") as HTMLInputElement).value).toBe("");
  fireEvent.change(screen.getByLabelText("Password"), { target: { value: "synthetic password" } });
  fireEvent.change(screen.getByLabelText("Authenticator code"), { target: { value: "123456" } });
  fireEvent.click(verify);
  await screen.findByRole("button", { name: "Update name" });
  expect(screen.getByRole("link", { name: "Open your workspace" }).getAttribute("href")).toBe("/workspace");
  expect(screen.queryByLabelText("Authenticator code")).toBeNull();
  expect(sessionStorage.length).toBe(0);
  expect(localStorage.length).toBe(0);
});
