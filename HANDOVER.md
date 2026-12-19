# Handover: steadyhand

**Updated:** 2026-12-19 12:44 WIB (clock read), session Steadyhand. The night is over (/goodmorning); normal rules apply. Current state only. Older content: `git show ea8e463:HANDOVER.md`.

**Freeze (Shyden, 2026-12-07):** still holds for new work, except #636, which is now under way (Shyden, 2026-12-18: "Start #636 now").

## State

Everything is committed and pushed; nothing of this session's is running. This file is on `docs/handover-2026-12-08`.
**#636** (P1, In Progress) is four stacked draft PRs, each merged after the one before it. Every check is green on all four heads except `sonarcloud` (no `SONAR_TOKEN`; parked item 1):

| PR | Branch | Head | What |
| --- | --- | --- | --- |
| #661 | `636-template-ci` | 79d0c39 | CI calls repo-template v0.4.3; Python and the old release path removed (AC1) |
| #662 | `636-extension-dev` | 134de8b | the built extension attached to each PR, then smoke-tested (AC2) |
| #663 | `636-local-checks` | 33821cc | the template's formatting, lint rules and pre-commit hook |
| #664 | `636-release` | 8aeb684 | RELEASING.md and the three store npm scripts (ACs 3 and 4, code side) |

- Red-first evidence is in each PR's comments. Not yet seen red on a planted finding: `sonarcloud`.
- **Waiting on repo-template** (session in folder repo-template): shyden-labs/repo-template#416 is merged (PR shyden-labs/repo-template#419, e553bb4); the release carrying it waits for Shyden's word, and that session will message when it is out. Also #421 there (P3): `setup-command` for its browsers job; `extension-browsers.yml` stays until then.
- Shyden's rulings: checks now, release later; delete the Python code; drop the old release path, keep the browser suite; a new SonarCloud organization for ShydenMcM.

## Parked for Shyden

On #636 (comment 7848080175). Admin steps before #661 can merge:
1. SonarCloud organization for ShydenMcM (key assumed `shydenmcm`, project `ShydenMcM_steadyhand`), import steadyhand, `SONAR_TOKEN` as a repo secret and as a Dependabot secret (the template's check says both).
2. Codecov: the report already arrives and shows without the app (API: 100%, 70 files, 9467c87); no status is posted, so install the app only if a Codecov status is to be a required check.
3. Settings > Actions > Policies: "Require lockfile".
4. **Corrected:** replace develop's 11 old required checks with the new names: the exact command is on #636 (comment 7853244667). (`repo-setup.ts` does not touch develop, and `--kind starter` is wrong for a repo with environments; `--kind web` comes with the switch to one `main`, AC5.)
5. **#245 rewording (#636 AC6)**: proposed on #245 (comment 7848189180) for the template's extension kind, with questions A (drop the build-twice check for attestation, recommended) and B (drop the old logs-workflow AC6, recommended). Approve or change before it is edited.
6. **#636 AC2 says "attested"; the template leaves DEV zips unattested on purpose.** Reword AC2 (recommended) or ask the template to attest them. On #636.
7. **repo-template's next release** (Shyden's word; that session recommends v0.5.0; it unblocks the most here, and #416 and #427 are both on its main): #636 ACs 3 and 4 wait on it (the store steps will hand projects TEMPLATE_ROOT).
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
- 06:08 WIB: PR #664 opened. Its 8 store-command tests were red on da00945 (run 50405606241), then green on abdab09 (run 50406993536).
- 06:10 WIB: progress page refreshed. Nothing else can move until a repo-template release or Shyden's setup, so this session marks itself ready for a fresh one.
- 07:15 WIB: #664 gained e3def01: Dependabot no longer holds back Shyden Labs' own releases (npm and actions), and template workflow bumps move in one pull request. Three tests red first locally, then 4,337 unit tests, types and lint green. The template's npm entry has the same gap: its session is ticketing it. Our three store scripts are identical to the template's at e4a93f3. The session's usage limit was reached here.
- 10:04 WIB: #664's CI read on e3def01: green but `sonarcloud`. Dry run of the template's extension steps at e553bb4: our three store scripts parse and refuse correctly (evidence on #664; no real store call made). Three small guide and label gaps sent to the repo-template session.
- 10:56 WIB: fresh session. #664 gained 8aeb684 (README: seven strategies, English only; it still promised Indonesian); CI read on it: green but `sonarcloud`. Swept the stack's tip for Python and old-release leftovers: none. Packages, actions and Dependabot alerts all current (TypeScript 7 still waits on typescript-eslint, whose range ends below 6.1). Sent the repo-template session our install times for shyden-labs/repo-template#421 (desktop tools 12 s median over 12 runs).
- 10:59 WIB: wrote and tried that generator against the template's main (e553bb4): both files parse, four calls get the subfolder, and the zip path they expect is the one `release:build` writes. Not run on GitHub: that needs the release.
- 11:24 WIB: the template merged `browsers.yml` and the guide fixes of #427 to its main (9d218ef), not released. The generator still fits. What moving off `extension-browsers.yml` takes is on #636 (last comment); it waits on shyden-labs/repo-template#421.
- 11:43 WIB: the repo-template session confirmed the release is parked for Shyden, no ETA; it will message when it is out. All work here is parked or waiting; the session waits inside its turn.
- 12:44 WIB: night ended. Report and parked questions sent to the repo-template session, which is gathering them for Shyden.

## Resume steps

1. `ListAgents`; read any repo-template message. If `~/.claude/run/night/active.json` exists, follow the Overnight rules and register with the watcher.
2. When a repo-template release carries #416: compare its docs/adopting.md store commands with the three scripts in `extension/package.json` on `636-release`; move every `uses:` pin up from v0.4.3 on #661 and carry it up the stack; on #664 add the entry workflows `release-extension.yml` and `promote-extension.yml` with `python3 .superpowers/sdd/636/make-entries.py <release tag> .github/workflows` (it fills in the pins and `working-directory: extension` on all four calls), run `gh actions-lock`. No tag, no deploy.
3. When Shyden has done parked items 1, 3 and 4: see `sonarcloud` red on a planted finding, remove it, then merge #661 to #664 in order; after each squash, bring develop into the next branch.
4. Waits go in a Bash call of their own: a commit, push or test in the same call holds the machine-wide test lock.
5. Progress page: https://claude.ai/artifact/LQUaFm9jQDeEkdqv8tmmqe (public: `shared_live: public`, title "Steadyhand Road to Release"; edit_version). Refreshed 2026-12-19 06:09 WIB (version 1797635359-b14b); read its live version first.

Progress (`.superpowers/sdd/estimates/progress.py`, read again 2026-12-19 06:08 WIB, unchanged): EXT first release 24 of 27 stories (89%), 21 points left; no pace-based ETA (the three left wait on the broker and store accounts). Board: 210 of 218 closed, 50 open points.
