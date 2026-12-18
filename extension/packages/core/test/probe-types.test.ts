// PROBE (Refs #636): a type error tsc reports and no other check does, to see typecheck red.
import { expect, test } from "vitest";

const probe: number = "not a number";

test("probe: typecheck fails on a type error", () => {
  expect(probe).toBeDefined();
});
