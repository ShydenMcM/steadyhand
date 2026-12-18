// PROBE (Refs #636): a failing browser test, to see the browsers check red.
import { expect, test } from "@playwright/test";

test("probe: the browsers check fails on a failing test", () => {
  expect(1).toBe(2);
});
