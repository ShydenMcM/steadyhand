// The packing of the built extension into the one zip DEV, TEST and PROD take (#636 AC2). The zip
// program is stood in here; tests/integration/build.test.ts runs the real one.
import { mkdir, mkdtemp, readdir, rm, stat, writeFile } from "node:fs/promises";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { afterEach, beforeEach, expect, test } from "vitest";
import { main, type Run, zip } from "../zip.ts";

let root = "";
let folder = "";
let target = "";
let calls: Parameters<Run>[] = [];

const record: Run = (...call) => {
  calls.push(call);
};

beforeEach(async () => {
  root = await mkdtemp(join(tmpdir(), "steadyhand-zip-"));
  folder = join(root, "dist");
  target = join(root, "release", "extension.zip");
  calls = [];
  await mkdir(folder);
  await writeFile(join(folder, "side-panel.js"), "panel", { mode: 0o755 });
  await writeFile(join(folder, "manifest.json"), "{}", { mode: 0o600 });
});

afterEach(async () => {
  await rm(root, { recursive: true, force: true });
});

test("the zip program is asked once, for every file in order, from inside the folder", () => {
  zip(folder, target, record);
  expect(calls).toHaveLength(1);
  const [program, args, options] = calls[0] ?? [];
  expect(program).toBe("zip");
  expect(args).toEqual(["-X", "-D", "-q", target, "manifest.json", "side-panel.js"]);
  expect(options?.cwd).toBe(folder);
  expect(options?.stdio).toBe("inherit");
});

test("the zip program keeps the caller's environment and runs in UTC, as a zip stores local time", () => {
  zip(folder, target, record);
  expect(calls[0]?.[2].env).toEqual({ ...process.env, TZ: "UTC" });
});

test("each file has the earliest time a zip can store and one mode before it is packed", async () => {
  zip(folder, target, record);
  expect(calls).toHaveLength(1);
  for (const name of ["manifest.json", "side-panel.js"]) {
    const file = await stat(join(folder, name));
    expect(file.mtime.toISOString(), name).toBe("1980-01-01T00:00:00.000Z");
    expect(file.mode & 0o777, name).toBe(0o644);
  }
});

test("an earlier zip is removed first, since the zip program would add to it", async () => {
  await mkdir(join(root, "release"));
  await writeFile(target, "an earlier zip");
  zip(folder, target, record);
  expect(calls).toHaveLength(1);
  expect(await readdir(join(root, "release"))).toEqual([]);
});

test("a failing zip program fails the packing", () => {
  expect(() => {
    zip(folder, target, () => {
      throw new Error("zip exited 12");
    });
  }).toThrow("zip exited 12");
});

test("run as a program, it packs the folder it is given", () => {
  main(true, folder, target, record);
  expect(calls.map(([program]) => program)).toEqual(["zip"]);
});

test.each([false, undefined])("not run as a program (%s), it packs nothing", (isProgram) => {
  main(isProgram, folder, target, record);
  expect(calls).toEqual([]);
});
