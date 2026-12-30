import { readFileSync } from "node:fs";
import { join } from "node:path";
import { expect, test } from "vitest";

const FILE = readFileSync(join(import.meta.dirname, "../../.github/dependabot.yml"), "utf8");

/** Every entry, from its own `- package-ecosystem:` line to the next, comments left out. */
const ENTRIES = FILE.split(/^ {2}- package-ecosystem: /m)
  .slice(1)
  .map((part) => part.replace(/^ *#.*\n/gm, ""));

test("the file has an entry for each of its three ecosystems", () => {
  expect(ENTRIES.map((part) => part.split("\n")[0])).toEqual([
    "'npm'",
    "'github-actions'",
    "'docker'",
  ]);
});

// Dependabot prefixes its pull request titles by itself only when it detects a convention in recent commits, so
// otherwise its titles are a bare "Bump ...", which fails `checks / pr-title` and never auto-merges. Every entry names
// the prefix, as the template does (shyden-labs/repo-template#531, after shyden-labs/playwright-devices#184).
test.each(ENTRIES.map((part) => [part.split("\n")[0], part] as const))(
  "%s titles its pull requests chore(<scope>): ...",
  (_ecosystem, part) => {
    expect(part).toContain("    commit-message:\n      prefix: 'chore'\n      include: 'scope'\n");
  },
);
