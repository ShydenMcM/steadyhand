import { readFileSync } from 'node:fs';
import { join } from 'node:path';
import { expect, test } from 'vitest';

const FILE = readFileSync(join(import.meta.dirname, '../../.github/dependabot.yml'), 'utf8');

/** One ecosystem's entry, from its own line to the next entry, comments left out. */
function entry(ecosystem: string): string {
  const found = FILE.split(/^ {2}- package-ecosystem: /m).find((part) => part.startsWith(`'${ecosystem}'`));
  return (found ?? '').replace(/^ *#.*\n/gm, '');
}

// The 7-day wait is for other people's releases. Shyden Labs' own are taken at once: repo-template's as
// shyden-labs/repo-template#413 sets it, and playwright-devices as Shyden ruled on 2026-11-20 (#579).
test.each([
  ['npm', '@shyden-labs/*'],
  ['github-actions', 'shyden-labs/*'],
])("%s updates do not hold back Shyden Labs' own releases", (ecosystem, name) => {
  expect(entry(ecosystem)).toContain(`    cooldown:\n      default-days: 7\n      exclude:\n        - '${name}'\n`);
});

test('every repo-template workflow called moves in one pull request', () => {
  const actions = entry('github-actions');
  expect(actions).toContain("      repo-template:\n        patterns:\n          - 'shyden-labs/repo-template*'\n");
  expect(actions).toMatch(/patch-updates:[\s\S]*exclude-patterns:[\s\S]*- 'shyden-labs\/repo-template\*'/);
});
