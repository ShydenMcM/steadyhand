// PROBE (Refs #636): a failing integration test, to see the template's integration check red.
import { expect, test } from "vitest";

test("probe: the integration check fails on a failing test", () => {
  expect(1).toBe(2);
});
