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
