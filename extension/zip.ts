/** The call that starts a program: Node's `execFileSync`, which the program passes in; a unit test
 * passes a stand-in. */
export type Run = (
  program: string,
  args: readonly string[],
  options: { cwd: string; env: NodeJS.ProcessEnv; stdio: "inherit" },
) => unknown;

/** Not written yet (#636 AC2): its tests are seen red first. */
export function zip(folder: string, target: string, run: Run): void {
  throw new Error(`no zip yet: ${folder} ${target} ${run.name}`);
}

/** Not written yet (#636 AC2). */
export function main(
  isProgram: boolean | undefined,
  folder: string,
  target: string,
  run: Run,
): void {
  throw new Error(`no program yet: ${String(isProgram)} ${folder} ${target} ${run.name}`);
}
