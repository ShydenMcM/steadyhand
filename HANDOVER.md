# Handover: steadyhand

**Updated:** 2027-01-01 18:02 WIB (clock read), session Steadyhand (shydens-macbook-local-fizzy-moon). NONSTOP run since 2026-12-26 07:48 WIB: follow `~/.claude/skills/nonstop/SKILL.md`, Nonstop rules, until /nonstop stop. Waits use one foreground call of up to 14 minutes (resume step 4); never mark ready only to wait. Current state only. Older content: `git show ea8e463:HANDOVER.md`.

**Freeze (Shyden, 2026-12-07; kept for the nonstop run, his answer of 2026-12-19):** no new work except #636. Plus #670 (his P0 ruling of 31 December). Waiting long is fine; use few tokens.

## State

Everything is committed and pushed; nothing of this session's is running. This file is on `docs/handover-2026-12-08`.
**#636** (P1, In Progress) is five stacked draft PRs, each merged after the one before it. All five took repo-template v0.5.0 on 2026-12-26 v0.5.1 (5f138e8) and v0.5.2 (cd050cc) on 2026-12-27, v0.6.0 (8665e77) on 2026-12-28. CI on the new heads: `zsh .superpowers/sdd/636/wait-prs.zsh` (waits for every run to end, 45 min at most, then prints each verdict); #661's run is fully green since 15:40 WIB (`sonarcloud` passed with the new token, run 52671978824); the others get `sonarcloud` on their next run:

| PR | Branch | Head | What |
| --- | --- | --- | --- |
| #661 | `636-template-ci` | 20bdabd | CI calls repo-template v0.6.0, with `concurrency` on `checks`; Python and the old release path removed (AC1) |
| #662 | `636-extension-dev` | 8a13192 | the built extension attached to each PR, then smoke-tested (AC2) |
| #663 | `636-local-checks` | 420df2f | the template's pre-commit hook; lint and format from `@shyden-labs/eslint-config` 0.6.0 |
| #664 | `636-release` | 30cb5b4 | `release-extension.yml` and `promote-extension.yml` from the template (v0.6.0), RELEASING.md and the three store npm scripts (ACs 3 and 4, code side) |
| #665 | `636-browsers` | c189f74 | the browser suite through the template's `browsers.yml` (check `browsers / browsers`); `extension-browsers.yml` deleted |

- Red-first evidence is in each PR's comments. **`sonarcloud`:** the v0.6.0 check passed a failed gate (probe PR #669, branch `636-sonar-probe`, planted S5852, draft, never merged; run 52716466768). The fix, shyden-labs/repo-template#540, merged to template main 89030e3 (31 Dec 07:16 WIB). With #669's `sonarcloud.yml` alone pinned there (head d8681f70), `sonarcloud / sonarcloud` is RED, gate FAILED, exit 3 (run 52869390348; #636 comment 8239215818; sent to repo-template session `zany-cosmos`, which messages when v0.7.0 is tagged; the tag waits on Shyden after its PR 542). On v0.7.0: bump all five, point #669 at the tag, rerun it and send the link to repo-template (#540 AC4), then merge #661 to #665 in order, then shut probe PR 669 and delete its branch.
- **repo-template v0.5.0 is taken** (2fa8915). The v0.5.0 note on #636 is comment 8079922379: after #665 merges, develop's required `browsers` becomes `browsers / browsers`.
- Shyden's rulings: checks now, release later; delete the Python code; drop the old release path, keep the browser suite; a new SonarCloud organization for ShydenMcM.

**#670** (P0, bug report form): branch `670-bug-form` (head 4ed867e), draft PR #671 stacked on #665 (`636-browsers`). Red 3cd7999 (24 of 24 failed), green 4ed867e (24 of 24; mutation "requires steps" caught). Local unit 4,371, lint, types, format green. CI on #671 green at 15:30 WIB (title needed `(Refs #670)`; fixed), merge=CLEAN; board Status In Progress (read back). Next: after #665 merges, retarget #671 to develop, merge when green, then see the form on GitHub's New issue page (DoD) and shut the ticket by hand.

## Parked for Shyden

On #636 (comment 7848080175). Admin steps before #661 can merge:
**Round of 30 December: items 1, 3, 4 and the consent were not reached; still parked for the next /nonstop questions round (step order then: the repo-template release with #505 first, expected as v0.6.1).** Earlier: Shyden answered 2026-12-27 "After the run" (relayed by /nonstop questions): not a block during the run; only keep the five PRs current with template releases.** Earlier answer (2026-12-26): "Early in the run (Recommended)". Watch for them; then prove `sonarcloud` red on a planted finding and merge #661 to #665 in order (resume step 3).
1. **DONE 2026-12-30** (Shyden's words typed in this session; see night log 15:45). SonarCloud organization for ShydenMcM (key assumed `shydenmcm`, project `ShydenMcM_steadyhand`), import steadyhand, `SONAR_TOKEN` as a repo secret and as a Dependabot secret (the template's check says both).
2. **Answered 2026-12-31 (/nonstop questions): Codecov app left off.** Codecov: the report already arrives and shows without the app (API: 100%, 70 files, 9467c87); no status is posted, so install the app only if a Codecov status is to be a required check.
3. **DONE 2026-12-30:** Actions policy 44082 "Require lockfile", Active, all workflows.
4. **DONE 2026-12-30 16:2x WIB** (Shyden ran it in his terminal via repo-template's round; read back here: strict true, exactly the 7 new names, app 15368; #661 now merge=CLEAN). Was: replace develop's 11 old required checks with the new names: the exact command is on #636 (comment 7853244667). (`repo-setup.ts` does not touch develop, and `--kind starter` is wrong for a repo with environments; `--kind web` comes with the switch to one `main`, AC5.)
5. **Answered 2026-12-19:** #245 reworded (attestation replaces build-twice; the logs criterion is gone). #245 stays open until the release is done.
6. **Answered:** #636 AC2 reworded; DEV builds are not attested.
7. **Answered 2026-12-26:** repo-template v0.5.0 is out and taken on all five PRs.
8. **Answered:** close #612 and #635 as not planned once #636 is done, not before.
9. **Store setup for TEST and PROD** (#636 AC6): full ordered list on #636 (comment 7853281328). Not needed for #661; wait with the store items until a real broker reader exists.
10. **Answered 2026-12-29, decided on shyden-labs/repo-template#417: ONE Chrome Web Store publisher, no second one.** The TEST item is a variant beside PROD: title names it (such as BETA), description says what it is for and links to PROD, published privately to trusted testers; each item keeps its own `CWS_SIGNING_KEY` in its environment; accepted limit: the one service account reaches both items. The #636 store list (item 9) is corrected by a comment of 2026-12-30. Guide text: shyden-labs/repo-template#529.
11. **Answered 2026-12-31 (/nonstop questions, relayed by repo-template): file it P0 and work it now** ("P0 are not only for defects. they're for \"must be done now\" work."). No consent file. Filed as #670 (P0, Estimate 2); draft PR #671. See State.

## Night log

Older lines: `.superpowers/sdd/night-log.md` (git-ignored) and this file's history.

- 16:25 WIB: develop's required checks replaced by Shyden (step 4), read back: 7 names, strict. #661 is CLEAN but NOT merged: waits for `sonarcloud` red on probe #669 after repo-template v0.7.0 (#540).
- 03:58 WIB (31 December): release watch ran out (no release; template still v0.6.0, #540 open). Progress page refreshed for the day (version 1798664325-26e6). Watch restarted.
- 07:24 WIB (31 December): repo-template#540 merged (89030e3). Probe #669 pinned to it: `sonarcloud / sonarcloud` red on the gate (run 52869390348). Waiting for v0.7.0. Context reached 30%: session marked ready; the background release watch was STOPPED (restart it: resume step 0, baseline v0.6.0).
- 07:25 WIB (31 December): fresh session (shydens-macbook-local-joyful-liskov). Heads unchanged, template still v0.6.0. Stale `watch-base` (v0.5.2) rebuilt; background release watch restarted (7000 s); marked `watching:`.
- 13:10 WIB (31 December): watches at 09:22 and 11:20 found no release (template still v0.6.0). Laptop restart prepared on Shyden's word (relayed by repo-template): the background release watch is DEAD (stopped); re-run it per resume step 0: `zsh .superpowers/sdd/636/watch.sh 7000` in the background, then mark `watching:`. Nothing else running; no Colima or simulator held.

- 15:18 WIB (31 December): /nonstop questions round: Shyden ruled the bug-form story P0, work now. Filed #670, built on `670-bug-form`, draft PR #671 (base 636-browsers). Watches at 13:14 and 15:11 found no release. Context at 30%: session marked ready; the background release watch is DEAD (stopped): resume step 0 re-runs it.
- 15:32 WIB (31 December): fresh session (shydens-macbook-local-fizzy-moon). #671's `checks / pr-title` was red (title lacked `(Refs #670)`): title fixed, CI green, merge=CLEAN. #670 moved to In Progress (read back). Re-ran the four old `sonarcloud` failures on #662 to #665 (cause, the missing token, fixed 30 Dec): attempt 2 failed differently, "The coverage report could not be downloaded in 3 tries" (a failed-jobs-only re-run cannot reach attempt 1's coverage artifact); left, since the v0.7.0 bump gives each a full run. Background release watch restarted (7000 s); marked `watching:`.
- 15:47 WIB (31 December): repo-template's round relayed: Codecov app stays off (parked item 2 answered); v0.7.0 is next on repo-template's list, which will message on the tag. No change on the watch.
- 00:08 WIB (1 January): watches every 14 min since 15:46 found no release (template still v0.6.0). Progress page refreshed for the day (version 1798736879-a301). Night log trimmed to the last 24 hours.
- 18:02 WIB (1 January): watches every 14 min until 18:01 found no release; template tags read directly at 14:27 (newest v0.6.0), so the watch works. No background watch running. Context reached 30%: session marked ready. Nothing running; no Colima or simulator held.

## Resume steps

0. **First:** read CI on the five new heads: `zsh .superpowers/sdd/636/wait-prs.zsh` (expect green but `sonarcloud`, and #665 `browsers / browsers` red until the template release with #505, expected v0.6.1). Then restart the background release watch (the loop in the 00:45 WIB, 29 December night-log line) and mark `watching:` with night-watch.py blocked.
1. `ListAgents`; read any repo-template message. If `~/.claude/run/night/active.json` exists, follow the Nonstop rules and register with the watcher.
2. **Done 2026-12-26:** v0.5.0 taken on #661 to #665. CI read on all five heads: everything passes except `sonarcloud`; `browsers / browsers` passed on #665. The required list for after #665 is on #636.
3. When #665 merges, tell the repo-template session (folder repo-template) its number, for criterion 5 of shyden-labs/repo-template#421 (`extension-browsers.yml` is deleted in #665).
   **Do not merge Dependabot's #666 (vite 8.4.5) or any PR into develop before #661:** develop's old `deploy-test.yml` deploys TEST on every push to develop, and a TEST deploy is Shyden's alone. #661 deletes that workflow; after it merges, Dependabot rebases #666, which can then merge when green.
   When Shyden has done parked items 1, 3 and 4: see `sonarcloud` red on a planted finding, remove it, then merge #661 to #665 in order; after each squash, bring develop into the next branch.
4. **Waiting is not a clear point: never run `night-watch.py ready` only because everything waits** (each restart spends the shared usage limit; goodnight rule 6 allows it only after a finished ticket or a compaction). Wait inside the turn, again and again: `zsh .superpowers/sdd/636/watch.sh 840` with the Bash call's `timeout` set to 900000 (the Stop hook's rule: one call, at most 15 minutes; it worked on 2026-12-25). No handover commit or message to repo-template while nothing changes; that session finds this one by its folder. (The script returns at once on a new template release, our secrets, develop's required checks or the run ending; its baseline is `watch-base` beside it: delete that after acting on a change). Waits go in a Bash call of their own: a commit, push or test in the same call holds the machine-wide test lock.
5. Progress page: https://claude.ai/artifact/LQUaFm9jQDeEkdqv8tmmqe (public: `shared_live: public`, title "Steadyhand Road to Release"; edit_version). Refreshed 2027-01-01 00:07 WIB (version 1798736879-a301); read its live version first.

Progress (`.superpowers/sdd/estimates/progress.py`, read again 2027-01-01 00:07 WIB): EXT first release 24 of 27 stories (89%), 21 points left; no pace-based ETA (nothing closed since 25 Dec; the three left wait on the broker and store accounts). Board: 210 of 221 closed, 54 open points; open #214 unscored.
