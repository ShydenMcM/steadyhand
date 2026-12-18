// PROBE (Refs #636): a failing unit test, to see the template's unit check red. Reverted before merge.
import { expect, test } from "vitest";

test("probe: the unit check fails on a failing test", () => {
  expect(1).toBe(2);
});
