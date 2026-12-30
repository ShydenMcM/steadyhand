import { readFileSync } from "node:fs";
import { join } from "node:path";
import { expect, test } from "vitest";

const ROOT = join(import.meta.dirname, "../..");
const FILE = readFileSync(join(ROOT, ".github/dependabot.yml"), "utf8");
const WORKSPACES: string[] =
  (
    JSON.parse(readFileSync(join(ROOT, "extension/package.json"), "utf8")) as {
      workspaces?: string[];
    }
  ).workspaces ?? [];

/** The npm entry, from its own `- package-ecosystem:` line to the next, comments left out. */
const NPM_ENTRY = (
  FILE.split(/^ {2}- package-ecosystem: /m).find((part) => part.startsWith("'npm'")) ?? ""
).replace(/^ *#.*\n/gm, "");

// A workspace folder listed beside its root makes Dependabot open a second pull request for that folder, bumping its
// package.json without the root lockfile, which `npm ci` refuses; the root alone covers every workspace
// (shyden-labs/repo-template#536, dependabot/dependabot-core#11487).
test("the extension declares its workspaces", () => {
  expect(WORKSPACES.length).toBeGreaterThan(0);
});

test.each(WORKSPACES)(
  "Dependabot's npm entry does not list the workspace folder %s",
  (workspace) => {
    expect(NPM_ENTRY).not.toContain(`'/extension/${workspace}'`);
  },
);

test("Dependabot's npm entry lists the workspace root /extension", () => {
  expect(NPM_ENTRY).toContain("'/extension'");
});
