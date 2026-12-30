// The release workflows' three store commands (#636 AC3), run through npm as repo-template's
// workflows run them: `npm run <script> -- <environment>`. The store client is the template's, found
// at TEMPLATE_ROOT; here a stand-in records what reaches it, so nothing is sent to the store.
import { spawnSync } from 'node:child_process';
import { mkdir, mkdtemp, readFile, rm, writeFile } from 'node:fs/promises';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { afterAll, beforeAll, expect, test } from 'vitest';

const EXTENSION = join(import.meta.dirname, '..', '..');

let templateRoot = '';
beforeAll(async () => {
  // A space in the path, so a command that forgets its quotes fails here.
  templateRoot = await mkdtemp(join(tmpdir(), 'steadyhand template '));
  await mkdir(join(templateRoot, 'scripts'));
  await writeFile(
    join(templateRoot, 'scripts', 'chrome-web-store.ts'),
    "import { writeFileSync } from 'node:fs';\n" +
      "writeFileSync(String(process.env['RECORD']), JSON.stringify(process.argv.slice(2)));\n" +
      "process.exit(Number(process.env['CLIENT_EXIT']));\n",
  );
});

afterAll(async () => {
  await rm(templateRoot, { recursive: true, force: true });
});

/** Runs one script as the workflow does, and returns its exit code and what the client was given. */
const run = async (script: string, environment: string, clientExit = 0): Promise<{ exit: number | null; args: unknown }> => {
  const record = join(templateRoot, `${script.replace(':', '-')}-${environment}-${String(clientExit)}.json`);
  const { status } = spawnSync('npm', ['run', script, '--', environment], {
    cwd: EXTENSION,
    env: {
      ...process.env,
      TEMPLATE_ROOT: templateRoot,
      RECORD: record,
      CLIENT_EXIT: String(clientExit),
      CWS_ITEM_ID: 'the-item',
      RELEASE_TAG: 'v0.2.0',
      ROLLBACK_TO: 'v0.1.0',
    },
  });
  return { exit: status, args: JSON.parse(await readFile(record, 'utf8').catch(() => 'null')) as unknown };
};

test.each(['test', 'prod'])('deploy:release uploads the release to the %s item, at its tag without the v', async (environment) => {
  expect(await run('deploy:release', environment)).toEqual({
    exit: 0,
    args: ['upload', '--item', 'the-item', '--version', '0.2.0', environment],
  });
});

test.each(['test', 'prod'])("test:smoke asks the store for the release's state on the %s item", async (environment) => {
  expect(await run('test:smoke', environment)).toEqual({
    exit: 0,
    args: ['status', '--item', 'the-item', '--version', '0.2.0', environment],
  });
});

test('rollback:release puts the prod item back to the earlier release, saying why', async () => {
  expect(await run('rollback:release', 'prod')).toEqual({
    exit: 0,
    args: ['rollback', '--item', 'the-item', '--to', '0.1.0', '--reason', 'PROD smoke failed', 'prod'],
  });
});

test.each(['deploy:release', 'test:smoke', 'rollback:release'])('%s fails when the store client refuses', async (script) => {
  const { exit, args } = await run(script, 'prod', 1);
  expect(args).not.toBeNull();
  expect(exit).toBe(1);
});
