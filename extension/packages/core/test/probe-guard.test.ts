// PROBE (Refs #636): covers the guard probe, so unit coverage passes and the guards run is reached.
import { expect, test } from "vitest";
import { probeGuard } from "../src/probe-guard.ts";

test("probe: the guard probe returns one", () => {
  expect(probeGuard()).toBe(1);
});
