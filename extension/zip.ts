/**
 * Packs the built extension into the one zip that DEV, TEST and PROD take (#636 AC2): `npm run
 * release:build` builds `dist/`, then runs this file. The same files always give the same bytes, as
 * in repo-template's stand-in extension: each file gets a fixed time and mode, the entries are
 * sorted, and the zip program leaves out owner ids, extra times (`-X`) and folder entries (`-D`).
 */
import { execFileSync } from "node:child_process";
import { chmodSync, mkdirSync, readdirSync, rmSync, utimesSync } from "node:fs";
import { dirname, join } from "node:path";

/** The earliest time a zip can store: 1980-01-01T00:00:00Z, in seconds since the epoch. */
const ZIP_EPOCH = 315_532_800;

/** The call that starts a program: Node's `execFileSync`, which the program passes in; a unit test
 * passes a stand-in. */
export type Run = (
  program: string,
  args: readonly string[],
  options: { cwd: string; env: NodeJS.ProcessEnv; stdio: "inherit" },
) => unknown;

/** Packs every file of `folder`, which holds no subfolder, at the root of a new zip at `target`. */
export function zip(folder: string, target: string, run: Run): void {
  const names = readdirSync(folder).sort();
  for (const name of names) {
    const file = join(folder, name);
    chmodSync(file, 0o644);
    utimesSync(file, ZIP_EPOCH, ZIP_EPOCH);
  }
  mkdirSync(dirname(target), { recursive: true });
  // The zip program adds to a zip that is already there.
  rmSync(target, { force: true });
  // A zip stores local time, so the program runs in UTC wherever it is built.
  run("zip", ["-X", "-D", "-q", target, ...names], {
    cwd: folder,
    env: { ...process.env, TZ: "UTC" },
    stdio: "inherit",
  });
}

/** Packs `folder` into `target` when Node runs this file as its program, and does nothing when it
 * is imported, as `build.ts` does. */
export function main(
  isProgram: boolean | undefined,
  folder: string,
  target: string,
  run: Run,
): void {
  if (isProgram) {
    zip(folder, target, run);
  }
}

main(
  import.meta.main,
  join(import.meta.dirname, "dist"),
  join(import.meta.dirname, "release", "extension.zip"),
  execFileSync,
);
