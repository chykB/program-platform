import { cleanup, render, screen, within } from "@testing-library/react";
import { afterEach, beforeEach, expect, test, vi } from "vitest";

import HomePage from "../app/page";
import StaffPage from "../app/staff/page";
import WorkspacePage from "../app/workspace/page";

const { requestHeaders } = vi.hoisted(() => ({ requestHeaders: vi.fn() }));
vi.mock("next/headers", () => ({ headers: requestHeaders }));
vi.mock("next/navigation", () => ({
  redirect: (target: string) => { throw new Error(`Redirect to ${target}`); },
  notFound: () => { throw new Error("Not found"); },
}));

const backend = "http://127.0.0.1:8000";
const cookie = "__Host-program-session=synthetic.local";
const send = vi.fn();

beforeEach(() => {
  vi.stubEnv("PROGRAM_PLATFORM_ENVIRONMENT", "test");
  vi.stubEnv("PROGRAM_PLATFORM_API_ORIGIN", backend);
  vi.stubGlobal("fetch", send);
  requestHeaders.mockResolvedValue(new Headers({
    cookie: "unrelated=synthetic; " + cookie,
    "x-role": "owner",
    "x-user-id": "forged",
  }));
});

afterEach(() => {
  cleanup();
  vi.unstubAllEnvs();
  vi.unstubAllGlobals();
  vi.resetAllMocks();
});

test("local public navigation has a skip link, current page and account entry", () => {
  render(<HomePage />);
  const main = screen.getByRole("main");
  const nav = within(screen.getByRole("navigation", { name: "Main navigation" }));
  expect(screen.getByRole("link", { name: "Skip to main content" }).getAttribute("href")).toBe(`#${main.id}`);
  expect(main.tabIndex).toBe(-1);
  expect(nav.getByRole("link", { name: "Home" }).getAttribute("aria-current")).toBe("page");
  expect(nav.getByRole("link", { name: "Account" }).getAttribute("href")).toBe("/account");
  expect(nav.queryByRole("link", { name: "Staff security" })).toBeNull();
});

test("hosted preview exposes public navigation and denies local workspace routes", async () => {
  vi.stubEnv("PROGRAM_PLATFORM_ENVIRONMENT", "staging");
  render(<HomePage />);
  const nav = within(screen.getByRole("navigation", { name: "Main navigation" }));
  expect(nav.getAllByRole("link").map((link) => link.textContent)).toEqual(["Home"]);
  await expect(WorkspacePage()).rejects.toThrow("Not found");
  await expect(StaffPage()).rejects.toThrow("Not found");
  expect(requestHeaders).not.toHaveBeenCalled();
  expect(send).not.toHaveBeenCalled();
});

test("verified participant sessions get their shell and forged role headers do not enable staff access", async () => {
  send.mockImplementation(() => Response.json({ staffSecurity: false }));
  render(await WorkspacePage());
  expect(screen.getByRole("heading", { level: 1, name: "Your workspace" })).toBeDefined();
  expect(screen.queryByRole("link", { name: "Staff security" })).toBeNull();
  expect(send).toHaveBeenCalledWith(backend + "/api/v1/workspace", expect.objectContaining({
    headers: { cookie }, cache: "no-store", redirect: "error",
  }));
  await expect(StaffPage()).rejects.toThrow("Not found");
});

test("session-bound assurance opens the staff self-service shell and is rechecked on the next request", async () => {
  send.mockImplementation(() => Response.json({ staffSecurity: true }));
  const workspace = render(await WorkspacePage());
  expect(screen.getByRole("link", { name: "Staff security" }).getAttribute("href")).toBe("/staff");
  workspace.unmount();

  render(await StaffPage());
  expect(screen.getByRole("heading", { level: 1, name: "Staff security" })).toBeDefined();
  expect(screen.getByRole("link", { name: "Staff security" }).getAttribute("aria-current")).toBe("page");
  expect(within(screen.getByRole("navigation")).getAllByRole("link").map((link) => link.textContent))
    .toEqual(["Home", "Account", "Workspace", "Staff security"]);
  send.mockResolvedValueOnce(new Response(null, { status: 401 }));
  await expect(StaffPage()).rejects.toThrow("Redirect to /account");
});

test("missing, duplicate or unverified cookies cannot grant workspace access", async () => {
  requestHeaders.mockResolvedValueOnce(new Headers());
  requestHeaders.mockResolvedValueOnce(new Headers({ cookie: `${cookie}; ${cookie}` }));
  await expect(WorkspacePage()).rejects.toThrow("Redirect to /account");
  await expect(StaffPage()).rejects.toThrow("Redirect to /account");
  expect(send).not.toHaveBeenCalled();
  send.mockResolvedValueOnce(new Response(null, { status: 403 }));
  await expect(WorkspacePage()).rejects.toThrow("Not found");
});

test("missing or malformed backend authorization fails closed", async () => {
  send.mockRejectedValueOnce(new Error("Unavailable"));
  send.mockResolvedValueOnce(Response.json({ staffSecurity: "true" }));
  send.mockResolvedValueOnce(new Response("invalid", { headers: { "Content-Type": "application/json" } }));
  await expect(WorkspacePage()).rejects.toThrow("Not found");
  await expect(StaffPage()).rejects.toThrow("Not found");
  await expect(WorkspacePage()).rejects.toThrow("Not found");
});
