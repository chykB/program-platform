import { cleanup, render, screen, within } from "@testing-library/react";
import { afterEach, expect, test } from "vitest";
import HomePage from "../app/page";

afterEach(cleanup);

test("the home page presents the platform title in the main landmark", () => {
  render(<HomePage />);

  const main = screen.getByRole("main");

  expect(within(main).getByRole("heading", { level: 1, name: "Program Platform" })).toBeDefined();
});
