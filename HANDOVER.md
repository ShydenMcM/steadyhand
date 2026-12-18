# Handover: steadyhand

**Updated:** 2026-12-19 05:26 WIB (clock read), session Steadyhand (was steadyhand-5c), OVERNIGHT (Shyden asleep since about 00:10 WIB; follow `~/.claude/skills/goodnight/SKILL.md`, Overnight rules, until /goodmorning). Current state only. Older content: `git show ea8e463:HANDOVER.md`.

**Freeze (Shyden, 2026-12-07):** still holds for new work, except #636, which is now under way (Shyden, 2026-12-18: "Start #636 now").

## State

- develop = origin/develop (c7116c2). This file is on `docs/handover-2026-12-08`.
- **#636 in PR #661 (draft)**, branch `636-template-ci`, base develop:
  - f3b130c: the switch. `pull-request.yml` calls repo-template v0.4.2 (`b3d8e18d…`) checks, sonarcloud, workflow-lint and dependabot-automerge on `working-directory: extension`. Temporary `extension-browsers.yml` holds the browser suite until shyden-labs/repo-template#379. New `dependabot.yml` (template layout), `actions.lock`. Removed: `ci.yml`, `deploy-test.yml`, `release-cut.yml`, `.githooks`, all Python (packages, pyproject, uv.lock, tests, scripts), `extension/audit.ts`. `extension/package.json`: `test:coverage` = unit then guards; coverage writes lcov. Two shell tests lost only their Python parity checks. README rewritten.
  - 2f8f07c: **probe round 1 (to revert before merge)**: failing unit, integration and browser tests, `.github/workflows/probe-red.yml` (shellcheck SC2086), and the PR title has no Conventional Commits prefix (pr-title probe).
  - Local on f3b130c: lint, format, typecheck, unit (4326 passed) green. Guards were not run locally (CI's suite); one guards hook timed out at load 20 locally, so CI judges it.
- Shyden's rulings this session: checks now, release later (ACs 2 to 4 wait on the template's extension kind, shyden-labs/repo-template#318, merged to its main, not released; repo-template-6e sends the tag); delete the Python code; drop the old release path, keep the browser suite; SonarCloud in a new organization for ShydenMcM.

## Red-first plan for AC1 (each new check seen red)

The template's verify job runs its steps in order and stops at the first failure, so each round's probe targets the last step still unproven:
- R1 (2f8f07c): unit/coverage, integration, browsers, workflow-lint, pr-title.
- R2: typecheck. R3: lint. R4: format. R5: build. R6: npm audit and dependency review (a devDependency with a known advisory).
- Then revert every probe, retitle the PR with a `ci:` prefix, and get a green run. SonarCloud can't run until Shyden's setup is done (parked).
Record each round's run id and the failing step's name on PR #661.

## Parked for Shyden

On #636 (comment 7848080175). Admin steps before #661 can merge:
1. SonarCloud organization for ShydenMcM (key assumed `shydenmcm`, project `ShydenMcM_steadyhand`), import steadyhand, `SONAR_TOKEN` as a repo secret and as a Dependabot secret (the template's check says both).
2. Codecov: the report already arrives and shows without the app (API: 100%, 70 files, 9467c87); no status is posted, so install the app only if a Codecov status is to be a required check.
3. Settings > Actions > Policies: "Require lockfile".
4. **Corrected:** replace develop's 11 old required checks with the new names: the exact command is in #636's newest comment. (`repo-setup.ts` does not touch develop, and `--kind starter` is wrong for a repo with environments; `--kind web` comes with the switch to one `main`, AC5.)
5. **#245 rewording (#636 AC6)**: proposed on #245 (comment 7848189180) for the template's extension kind, with questions A (drop the build-twice check for attestation, recommended) and B (drop the old logs-workflow AC6, recommended). Approve or change before it is edited.
6. **#636 AC2 says "attested"; the template leaves DEV zips unattested on purpose.** Reword AC2 (recommended) or ask the template to attest them. On #636.
7. **repo-template's next release** (Shyden's word): #636 ACs 3 and 4 wait on it (the store steps will hand projects TEMPLATE_ROOT).
8. **#612 and #635** describe the old develop/main release model: shut both as not planned when #636 is done (recommended). On #612.
9. **Store setup for TEST and PROD** (#636 AC6): full ordered list on #636 (comment 7853281328). Not needed for #661; wait with the store items until a real broker reader exists.
10. **shyden-labs/repo-template#417**: one store account for TEST and PROD, or one each (parked by the template session). Make no store items before it is settled.

## Night log

- (Times in this log before 00:34 were guessed, not read, and are dropped; order is right.) PR #661 opened (draft), probe round 1 pushed. Inventory and parked steps on #636.
- Progress page refreshed (saved 00:26 WIB, read from the save). Probe files for rounds 2 to 4 drafted in the session scratchpad (lost on /clear; trivial to rewrite: a type error in a test file, a `let` never reassigned, an unformatted JSON file).
- Round 1 read: workflow-lint, browsers and pr-title red on their probes; verify and integration failed at Install (npm install-scripts warning for esbuild). Fixed in 6248480 (`allowScripts` denies esbuild, fsevents); re-probing unit, coverage and integration on that head. Evidence on PR #661.
- #245 rewording drafted and parked on #245.
- Round 1b: unit and integration red on their probes; build, format, lint, typecheck passed on CI. Round 2 (389d6bd, uncovered `packages/core/src/probe-uncovered.ts`) pushed for the coverage threshold. Next: R3 guards (a `number` declaration in core, covered by a probe test), R4 typecheck, R5 lint, R6 format, R7 build, R8 audit + dependency review.
- 00:38 WIB (clock read): round 2 coverage threshold red; a real SC2154 finding in extension-browsers.yml fixed (printenv). Round 3 (4007868, guards: `number` in core) pushed.
- 00:45 WIB: round 3 guards red (core-rules, 2 failed); round 4 (c22fc94, typecheck) pushed, with .gitignore trimmed.
- 00:48 WIB: round 4 typecheck red (TS2322); round 5 (9e3e57c, lint: prefer-const in extension/probe-lint.ts) pushed.
- 00:51 WIB: round 5 lint red (prefer-const); round 6 (716ba65, format: extension/probe-format.json) pushed. Round 7 plan: a missing import in packages/shell/src/content-script.ts so esbuild fails.
- 00:54 WIB: round 6 format red; round 7 (a2e4d63, build: missing import in content-script.ts, REVERT that line) pushed. Round 8: a devDependency with a known advisory, for npm audit and dependency review.
- 00:57 WIB: round 7 build red; round 8 (cb59916, minimist 1.2.5 devDependency) pushed. After it: `npm uninstall minimist` in extension/, retitle the PR `ci: …`, push, expect every check green but sonarcloud (needs Shyden's setup).
- 01:00 WIB: round 8 audit + dependency review red. All probes removed (8d4da52), PR retitled `ci: …`; clean run started. Only sonarcloud is unproven (Shyden's setup).
- 01:03 WIB: clean run on 8d4da52 green except sonarcloud (SONAR_TOKEN missing). Codecov upload succeeded without the app (item 2 may be unneeded). #636 waits on Shyden's setup (Parked) and on the template's extension release.
- 03:2x-03:34 WIB: watcher resumed the session. The repo-template session is now `shydens-macbook-local-toasty-tower`; findings delivered. #661 moved to v0.4.3 (9467c87). **PR #662**, branch `636-extension-dev`, stacked on 636-template-ci: AC2. `extension/zip.ts`, `npm run release:build`, jobs `extension-dev` and `smoke-dev`. Red seen on run 50381901769, code pushed; smoke-dev seen red on its probe, probe removed, clean run 50383532924 green but sonarcloud; the attached zip matches a local build byte for byte.
- Store commands for AC3: `node "$TEMPLATE_ROOT/scripts/chrome-web-store.ts" ...`, copy nothing. `test:smoke` is taken by the Playwright smoke and the contract wants that name for the store status: rename then. RELEASING.md still describes the old develop to main cut: rewrite with AC3.
- 03:50 WIB: third stacked branch `636-local-checks` (on 636-extension-dev): template formatting (181 files), lint rules, husky pre-commit. Merge order when Shyden's setup is done: #661, then the two on top (after each squash merge the next branch takes develop in). `core.hooksPath` is now `extension/.husky/_`.
- 04:01 WIB: PR #663 green but sonarcloud (run 50385654182). #636 moved to In Progress. The template's TEMPLATE_ROOT change is in its CI (PR shyden-labs/repo-template#412). Two more template bugs proven by dry run and reported to its session: the guide's store command as an npm script is refused for the appended environment name; the hotfix put-back on TEST sees the wrong tag.
- 04:03 WIB: store setup list written from Google's docs. Raised with the repo-template session (now `shydens-macbook-local-generic-pnueli`): a `test` job's sign-in covers the PROD item, so a rollback needs no approval in principle. Versions checked: all newest (TypeScript 7 waits on typescript-eslint).
- 04:28 WIB: shyden-labs/repo-template#412 merged. #416 (P0: trailing environment name, RELEASE_TAG) is next there, then a release on Shyden's word. Fourth stacked branch `636-release` (6b5c9a2, pushed, no PR): RELEASING.md rewritten, Playwright smoke renamed `smoke:dev`. Still to add there once #416 is in: entry workflows `release-extension.yml` and `promote-extension.yml` (made with docs/adopting.md's sed at the released tag, `working-directory: extension`), and npm scripts `deploy:release`, `test:smoke`, `rollback:release` as that guide then writes them.
- 05:26 WIB: SonarCloud's source list corrected (named the deleted audit.ts; lacked zip.ts) and carried up the stack. Heads: #661 79d0c39, #662 134de8b, #663 33821cc, `636-release` 6e978d8 (no PR). All three PRs green but sonarcloud. The template will add a `setup-command` to its browsers job (shyden-labs/repo-template#421, P3): extension-browsers.yml stays until then.

## Resume steps

1. `ListAgents`; read messages from repo-template-6e. Register with the night watcher if the night is on.
2. Read the three stacked PRs' runs on their heads (#661 `636-template-ci`, #662 `636-extension-dev`, `636-local-checks`); all should be green but sonarcloud. Then ACs 3 and 4 once the template release is out.
3. Progress page: https://claude.ai/artifact/LQUaFm9jQDeEkdqv8tmmqe (public: `shared_live: public`, title "Steadyhand Road to Release"; edit_version). Refreshed 2026-12-19 03:54 WIB (version 1797627201-8ac6).

Progress (`.superpowers/sdd/estimates/progress.py`, 2026-12-18 21:26 WIB): EXT first release 24 of 27 stories (89%), 21 points left; no pace-based ETA (the three left wait on the broker and store accounts). Board: 210 of 218 closed, 50 open points.
