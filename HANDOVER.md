# Handover: steadyhand

**Updated:** 2026-12-27 14:34 WIB (clock read), session Steadyhand. NONSTOP run since 2026-12-26 07:48 WIB: follow `~/.claude/skills/nonstop/SKILL.md`, Nonstop rules, until /nonstop stop. Waits use one foreground call of up to 14 minutes (resume step 4); never mark ready only to wait. Current state only. Older content: `git show ea8e463:HANDOVER.md`.

**Freeze (Shyden, 2026-12-07; kept for the nonstop run, his answer of 2026-12-19):** no new work except #636. Waiting long is fine; use few tokens.

## State

Everything is committed and pushed; nothing of this session's is running. This file is on `docs/handover-2026-12-08`.
**#636** (P1, In Progress) is five stacked draft PRs, each merged after the one before it. All five took repo-template v0.5.0 on 2026-12-26 v0.5.1 (5f138e8) and v0.5.2 (cd050cc) on 2026-12-27. CI on the new heads: `zsh .superpowers/sdd/636/wait-prs.zsh` (waits for every run to end, 45 min at most, then prints each verdict); #661's run is green but `sonarcloud` (no `SONAR_TOKEN`; parked item 1):

| PR | Branch | Head | What |
| --- | --- | --- | --- |
| #661 | `636-template-ci` | e235b73 | CI calls repo-template v0.5.2, with `concurrency` on `checks`; Python and the old release path removed (AC1) |
| #662 | `636-extension-dev` | 2652954 | the built extension attached to each PR, then smoke-tested (AC2) |
| #663 | `636-local-checks` | 494df2b | the template's formatting, lint rules and pre-commit hook |
| #664 | `636-release` | 91f1a0c | `release-extension.yml` and `promote-extension.yml` from the template (v0.5.2), RELEASING.md and the three store npm scripts (ACs 3 and 4, code side) |
| #665 | `636-browsers` | 98e859f | the browser suite through the template's `browsers.yml` (check `browsers / browsers`); `extension-browsers.yml` deleted |

- Red-first evidence is in each PR's comments. Not yet seen red on a planted finding: `sonarcloud`.
- **repo-template v0.5.0 is taken** (2fa8915). The v0.5.0 note on #636 is comment 8079922379: after #665 merges, develop's required `browsers` becomes `browsers / browsers`.
- Shyden's rulings: checks now, release later; delete the Python code; drop the old release path, keep the browser suite; a new SonarCloud organization for ShydenMcM.

## Parked for Shyden

On #636 (comment 7848080175). Admin steps before #661 can merge:
**Items 1, 3 and 4 (and the bug-form consent): Shyden answered 2026-12-27 "After the run" (relayed by /nonstop questions): not a block during the run; only keep the five PRs current with template releases.** Earlier answer (2026-12-26): "Early in the run (Recommended)". Watch for them; then prove `sonarcloud` red on a planted finding and merge #661 to #665 in order (resume step 3).
1. SonarCloud organization for ShydenMcM (key assumed `shydenmcm`, project `ShydenMcM_steadyhand`), import steadyhand, `SONAR_TOKEN` as a repo secret and as a Dependabot secret (the template's check says both).
2. Codecov: the report already arrives and shows without the app (API: 100%, 70 files, 9467c87); no status is posted, so install the app only if a Codecov status is to be a required check.
3. Settings > Actions > Policies: "Require lockfile".
4. **Corrected:** replace develop's 11 old required checks with the new names: the exact command is on #636 (comment 7853244667). (`repo-setup.ts` does not touch develop, and `--kind starter` is wrong for a repo with environments; `--kind web` comes with the switch to one `main`, AC5.)
5. **Answered 2026-12-19:** #245 reworded (attestation replaces build-twice; the logs criterion is gone). #245 stays open until the release is done.
6. **Answered:** #636 AC2 reworded; DEV builds are not attested.
7. **Answered 2026-12-26:** repo-template v0.5.0 is out and taken on all five PRs.
8. **Answered:** close #612 and #635 as not planned once #636 is done, not before.
9. **Store setup for TEST and PROD** (#636 AC6): full ordered list on #636 (comment 7853281328). Not needed for #661; wait with the store items until a real broker reader exists.
10. **shyden-labs/repo-template#417, researched there:** Google allows a TEST copy if its title names it as one (such as BETA) and its description links to the PROD item. Recommended there: one developer account with two publishers, one for PROD and one for TEST, each with its own service account (a second publisher can be created once only; its cost is not stated). It is parked for Shyden in that session; make no store items until he answers.
11. **Answered 2026-12-26 (relayed by the nonstop session, his words: "P2, I give consent (Recommended)"):** Shyden creates the one-time consent file the defects-are-P0 hook names; then file `.superpowers/sdd/bug-form/story.json` at P2 (set `"priority": "P2"` first; the board id is in `.superpowers/sdd/estimates/progress.py`). Its build still waits behind #636 (freeze).
   Earlier text: **New, 2026-12-25: steadyhand has no bug-report form** (global rule of 2026-12-13; repo-template added its own in shyden-labs/repo-template#447, 5066579). Story ready at `.superpowers/sdd/bug-form/story.json` (Estimate 2; the board id is in `.superpowers/sdd/estimates/progress.py`). The defects-are-P0 hook refused filing it at P2 because it names "bug". Question for Shyden: P2 (recommended: a missing form is a rules gap, not a defect in shipped code, and P0 would rank it above #636) or P0? P2 needs his one-time consent, the file the hook names; P0 can be filed as it stands. Not built (freeze).

## Night log

Older lines: `.superpowers/sdd/night-log.md` (git-ignored) and this file's history.

- 06:08 WIB: PR #664 opened. Its 8 store-command tests were red on da00945 (run 50405606241), then green on abdab09 (run 50406993536).
- 06:10 WIB: progress page refreshed. Nothing else can move until a repo-template release or Shyden's setup, so this session marks itself ready for a fresh one.
- 07:15 WIB: #664 gained e3def01: Dependabot no longer holds back Shyden Labs' own releases (npm and actions), and template workflow bumps move in one pull request. Three tests red first locally, then 4,337 unit tests, types and lint green. The template's npm entry has the same gap: its session is ticketing it. Our three store scripts are identical to the template's at e4a93f3. The session's usage limit was reached here.
- 10:04 WIB: #664's CI read on e3def01: green but `sonarcloud`. Dry run of the template's extension steps at e553bb4: our three store scripts parse and refuse correctly (evidence on #664; no real store call made). Three small guide and label gaps sent to the repo-template session.
- 10:56 WIB: fresh session. #664 gained 8aeb684 (README: seven strategies, English only; it still promised Indonesian); CI read on it: green but `sonarcloud`. Swept the stack's tip for Python and old-release leftovers: none. Packages, actions and Dependabot alerts all current (TypeScript 7 still waits on typescript-eslint, whose range ends below 6.1). Sent the repo-template session our install times for shyden-labs/repo-template#421 (desktop tools 12 s median over 12 runs).
- 10:59 WIB: wrote and tried that generator against the template's main (e553bb4): both files parse, four calls get the subfolder, and the zip path they expect is the one `release:build` writes. Not run on GitHub: that needs the release.
- 11:24 WIB: the template merged `browsers.yml` and the guide fixes of #427 to its main (9d218ef), not released. The generator still fits. What moving off `extension-browsers.yml` takes is on #636 (last comment); it waits on shyden-labs/repo-template#421.
- 11:43 WIB: the repo-template session confirmed the release is parked for Shyden, no ETA; it will message when it is out. All work here is parked or waiting; the session waits inside its turn.
- 12:44 WIB: night ended. Report and parked questions sent to the repo-template session, which is gathering them for Shyden.
- 14:01 WIB: Shyden's answers relayed by the repo-template session and applied (items 5 to 8, 10). Left for Shyden: items 1, 3 and 4.
- 14:08 WIB: nonstop run started; freeze kept; waiting for v0.5.0 and Shyden's items 1, 3 and 4.
- 15:06 WIB: resumed by the watcher. The repo-template session (now `shydens-macbook-local-piped-nova`) says v0.5.0 comes after its PRs 430 and 423, with no reliable ETA, and will also carry `setup-command` (#421).
- 16:02 WIB: PR #665 opened: `test:browsers` and `tests/browser/display.sh`, both seen missing on CI first, then green (run 50467356798). Evidence on the PR.
- 16:05 WIB: #665's title corrected (its check wants `Refs #636`); green but `sonarcloud`. Waiting on the v0.5.0 tag; then send the repo-template session the run of the `browsers.yml` call.
- 16:49 WIB: no change since 16:06; clear point, marked ready for a fresh session.
- 17:07 WIB: fresh session (shydens-macbook-local-zippy-blanket). State checked: five heads unchanged, only `sonarcloud` red (the CANCELLED `browsers` runs on #662 and #663 were superseded by green ones). Template main is now 1a76984: `browsers.yml` takes `setup-command` as step 2 assumes, and `make-entries.py` run against it differs from the last trial only in the pinned commits. Parked item 10 updated. Still waiting on v0.5.0.
- 17:46 WIB: fresh session (shydens-macbook-local-partitioned-moon). State checked: five heads unchanged, only `sonarcloud` red (the `pr-title` failure listed on #665 is the run before its title was corrected; the later run is green). Template still at v0.4.3. The repo-template session (now `shydens-macbook-local-vivid-corbato`) has the new name to message.
- 17:53 WIB: reviewed the stack's tip (360ac98) for gaps, none found: no use of the old `test:browser` name, every `npm run` name in docs and workflows exists, and the Sonar paths all exist, do not overlap and leave out only config files (269 tracked files). No open Dependabot alerts; all 18 direct packages newest except TypeScript 6.0.3 (7.1.2 is out; typescript-eslint takes below 6.1.0). No need to repeat these until a head or a release changes.
- 17:55 WIB: fresh session (shydens-macbook-local-dynamic-petal); the repo-template session has the new name. State checked: five heads unchanged, template still at v0.4.3, nothing to do but wait.
- 18:01 WIB: template main still 1a76984, so the 17:07 trial stands. Its draft PR 431 moves the lint and format settings into a package, `@shyden-labs/eslint-config`, due in v0.6.0: #663 carries a copy of those settings, so swapping the copy for the package is a later step, not part of the v0.5.0 move.
- 18:58 WIB: no change since 18:01 (no v0.5.0, no new secrets or required checks); clear point, marked ready for a fresh session. Its name changes: tell the repo-template session.
- 19:17 WIB: fresh session (shydens-macbook-local-tidy-widget); the repo-template session (now `shydens-macbook-local-twinkly-fern`) has the new name. State checked: five heads unchanged, only `sonarcloud` red, template still at v0.4.3; no change from 19:01 to 19:16. The usage limit was reached; marked ready for a fresh session, whose name changes: tell the repo-template session.
- 20:21 WIB: fresh session (shydens-macbook-local-optimized-sun); the repo-template session (now `shydens-macbook-local-tranquil-prism`) has the new name. State checked: five heads unchanged, template still at v0.4.3; no change from 20:06 to 20:20. Waits now use `watch.sh 50`, under a minute each.
- 20:25 WIB: template main is now 69e98ff: `make-entries.py` still writes both files with four calls. New for us: the `concurrency` block (resume step 2). Its draft PR 443 only adds optional `runner` and `script` inputs to `browsers.yml`, so step 2's call still fits.
- 20:30 WIB: fresh session (shydens-macbook-local-synthetic-flask); the repo-template session (still `shydens-macbook-local-tranquil-prism`) has the new name. State checked: five heads unchanged, only `sonarcloud` red, template still at v0.4.3, its main still 69e98ff.
- 20:55 WIB: fresh session (shydens-macbook-local-iterative-whistle); the repo-template session (still `shydens-macbook-local-tranquil-prism`) has the new name. State checked: five heads unchanged, only `sonarcloud` red, template still at v0.4.3, its main still 69e98ff.
- 21:12 WIB: no change from 20:57 to 21:11 (no v0.5.0, no new secrets or required checks); clear point, marked ready for a fresh session. Its name changes: tell the repo-template session.
- 21:14 WIB: fresh session (shydens-macbook-local-reflective-starlight); the repo-template session (still `shydens-macbook-local-tranquil-prism`) has the new name. State checked: five heads unchanged, only `sonarcloud` red, no new template release.
- 21:31 WIB: fresh session (shydens-macbook-local-merry-hoare); the repo-template session has the new name. State checked: five heads unchanged, only `sonarcloud` red on the latest runs, no new template release.
- 22:05 WIB: no change from 21:31 to 22:05 (no v0.5.0, no new secrets or required checks, template main still 69e98ff); all five PRs merge cleanly, 0 open Dependabot alerts. Clear point, marked ready for a fresh session. Its name changes: tell the repo-template session.
- 22:12 WIB: fresh session (shydens-macbook-local-breezy-bear); the repo-template session (still `shydens-macbook-local-tranquil-prism`) has the new name. State checked: five heads unchanged, only `sonarcloud` red, template still at v0.4.3.
- 22:21 WIB: no change from 22:12 to 22:21 (no v0.5.0, no new secrets or required checks); clear point, marked ready for a fresh session. Its name changes: tell the repo-template session.
- 22:25 WIB: fresh session (shydens-macbook-local-curried-biscuit); the repo-template session (still `shydens-macbook-local-tranquil-prism`) has the new name. State checked: five heads unchanged, only `sonarcloud` red, template still at v0.4.3.
- 22:32 WIB: fresh session (shydens-macbook-local-transient-bentley); the repo-template session (still `shydens-macbook-local-tranquil-prism`) has the new name. State checked: five heads unchanged, only `sonarcloud` red, template still at v0.4.3.
- 22:52 WIB: template main is now c12d2bb (its PR 443 merged): `make-entries.py` run against it gives the same two files bar the pinned commits, and `browsers.yml` keeps its defaults, so step 2 still fits. Its open PR 446 only adds an optional list of browsers to install. No v0.5.0 yet, no new secrets or required checks.
- 23:13 WIB: fresh session (shydens-macbook-local-swirling-trinket); the repo-template session (now `shydens-macbook-local-parallel-sonnet`) has the new name. State checked: five heads unchanged, only `sonarcloud` red, template still at v0.4.3. Its main is now 43204b6 (PR 446 merged: `browsers.yml` takes an optional list of browsers to install; left out, it installs all as before, so step 2 still fits).
- 23:24 WIB: fresh session (shydens-macbook-local-cheeky-hopcroft); the repo-template session (now `shydens-macbook-local-parallel-sonnet`) has the new name. State checked: five heads unchanged, only `sonarcloud` red, template main still 43204b6, no v0.5.0.
- 00:02 WIB (20 December): no change from 23:24 to 00:01 (no v0.5.0, no new secrets or required checks, template main still 43204b6); the day's progress page refresh is done. Clear point, marked ready for a fresh session. Its name changes: tell the repo-template session.
- 00:07 WIB: fresh session (shydens-macbook-local-twinkly-biscuit); the repo-template session (still `shydens-macbook-local-parallel-sonnet`) has the new name. State checked: five heads unchanged, only `sonarcloud` red, template main still 43204b6, no v0.5.0.
- 01:06 WIB: fresh session (shydens-macbook-local-optimized-tiger); the repo-template session (now `shydens-macbook-local-jazzy-reef`) has the new name. State checked: five heads unchanged, only `sonarcloud` red on #661, template main still 43204b6, no v0.5.0.
- 01:13 WIB: fresh session (shydens-macbook-local-woolly-tiger); the repo-template session (still `shydens-macbook-local-jazzy-reef`) has the new name. State checked: five heads unchanged, only `sonarcloud` red (the `pr-title` failure listed on #665 and the cancelled `browsers` runs on #662 and #663 were each followed by a pass on the same head), template main still 43204b6, no v0.5.0.
- 01:21 WIB: fresh session (shydens-macbook-local-binary-puppy); the repo-template session (still `shydens-macbook-local-jazzy-reef`) has the new name. State checked: five heads unchanged, only `sonarcloud` red, template main still 43204b6, no v0.5.0.
- 21:57 WIB (25 December): fresh session (Steadyhand). Five heads unchanged, no v0.5.0 (latest v0.4.3), template main 5066579 (only the bug form, shyden-labs/repo-template#448). Bug-form gap found; filing refused by the P0 hook, parked as item 11.
- 02:35 WIB (26 December): Shyden ended the nonstop run. Nothing changed from 22:00 to 02:35 (no v0.5.0). Loop stopped; run report with every parked question sent to the session that stopped the run.
- 07:18 WIB: repo-template v0.5.0 released (its session's message, tag read: 2fa8915). Taken on all five PRs; unit, lint and types green locally on each; pushed. #636 comment 8079922379; PR texts of #661, #664 and #665 updated.
- 07:24 WIB: CI read on all five v0.5.0 heads: only `sonarcloud` red (no token). The post-#665 required-check list is on #636. Two questions sent to the nonstop session for Shyden (bug-form priority; when admin steps 1, 3 and 4 happen).
- 07:48 WIB: Shyden's two answers relayed (bug form P2 with his consent; admin steps early in the nonstop run). Waiting for the nonstop session's start message.
- 17:45 WIB: still waiting on admin steps 1, 3, 4 and the consent file (/nonstop questions answered: none new, four pending actions listed). #666 (vite patch) is green but left unmerged: a merge into develop would deploy TEST.
- 08:02 WIB (27 December): no change overnight (no token, develop's checks unchanged, no consent file). Progress page refreshed for the day.
- 13:52 WIB: repo-template v0.5.1 (5f138e8) released; all five PRs moved to it with `.superpowers/sdd/636/bump-template.py` (#665's lockfile conflict resolved by regenerating), unit/lint/types green, pushed; PR texts updated. Watch baseline reset to v0.5.1.
- 13:58 WIB: CI on the five v0.5.1 heads: everything passes but `sonarcloud` (#664's cancelled extension-browsers run is a duplicate; its twin on the same head passed). Every piece of work now waits on Shyden: marked blocked with `night-watch.py blocked` (goodnight rule 4, changed 2026-12-27); on waking, run `night-watch.py unblocked $PPID`.
- 14:34 WIB: repo-template v0.5.2 (cd050cc; workflow-lint reads through the API). All five moved with bump-template.py, #665's lockfile regenerated, unit/lint/types green, pushed, PR texts updated. Session unblocked; CI watched in the background.
- 14:40 WIB: CI on the five v0.5.2 heads: everything passes but `sonarcloud`. Blocked on Shyden again (four actions), with a background watch on secrets, develop's checks, template releases and the consent file.
- 20:41 WIB: the 6-hour watch ended with no change; watch restarted, still blocked on Shyden's four actions.
- 23:06 WIB: Shyden: the setup steps come after the run. #636 is no longer reported as blocked; the session marks itself `watching: repo-template releases` and only bumps the five PRs on a new release.
- 05:45 WIB (28 December): no template release overnight; progress page refreshed; release watch restarted.

## Resume steps

1. `ListAgents`; read any repo-template message. If `~/.claude/run/night/active.json` exists, follow the Nonstop rules and register with the watcher.
2. **Done 2026-12-26:** v0.5.0 taken on #661 to #665. CI read on all five heads: everything passes except `sonarcloud`; `browsers / browsers` passed on #665. The required list for after #665 is on #636.
3. When #665 merges, tell the repo-template session (folder repo-template) its number, for criterion 5 of shyden-labs/repo-template#421 (`extension-browsers.yml` is deleted in #665).
   **Do not merge Dependabot's #666 (vite 8.4.5) or any PR into develop before #661:** develop's old `deploy-test.yml` deploys TEST on every push to develop, and a TEST deploy is Shyden's alone. #661 deletes that workflow; after it merges, Dependabot rebases #666, which can then merge when green.
   When Shyden has done parked items 1, 3 and 4: see `sonarcloud` red on a planted finding, remove it, then merge #661 to #665 in order; after each squash, bring develop into the next branch.
4. **Waiting is not a clear point: never run `night-watch.py ready` only because everything waits** (each restart spends the shared usage limit; goodnight rule 6 allows it only after a finished ticket or a compaction). Wait inside the turn, again and again: `zsh .superpowers/sdd/636/watch.sh 840` with the Bash call's `timeout` set to 900000 (the Stop hook's rule: one call, at most 15 minutes; it worked on 2026-12-25). No handover commit or message to repo-template while nothing changes; that session finds this one by its folder. (The script returns at once on a new template release, our secrets, develop's required checks or the run ending; its baseline is `watch-base` beside it: delete that after acting on a change). Waits go in a Bash call of their own: a commit, push or test in the same call holds the machine-wide test lock.
5. Progress page: https://claude.ai/artifact/LQUaFm9jQDeEkdqv8tmmqe (public: `shared_live: public`, title "Steadyhand Road to Release"; edit_version). Refreshed 2026-12-28 05:45 WIB (version 1798411484-471f); read its live version first.

Progress (`.superpowers/sdd/estimates/progress.py`, read again 2026-12-27 08:02 WIB, unchanged): EXT first release 24 of 27 stories (89%), 21 points left; no pace-based ETA (the three left wait on the broker and store accounts). Board: 210 of 218 closed, 50 open points.
