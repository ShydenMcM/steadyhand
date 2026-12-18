# Handover: steadyhand

**Updated:** 2026-12-18 (WIB), mid-session, fully auto. Current state only. Older content: `git show 3610f3c:HANDOVER.md`.

**FREEZE (Shyden, 2026-12-07), lifted for #643 and #646 only** (Shyden 2026-12-18: "yes do what's necessary"): every other new work still waits for the new CI (#636). repo-template-6e (2026-12-18, from Shyden): carry on; when it messages that v0.3.2 is out (after repo-template#390, #382), implement it at once.

**Direction (#214):** a TypeScript Chrome extension reading the user's broker page. The broker readers (#242, #243) and the release (#245) wait on the broker account; #245 also waits on Shyden approving the Chrome Web Store fee.

## State

- **Done 2026-12-18:** #643 (Edge 159 button re-cut, timer-based screen ceilings; PR #650, 583767d), #646 (Node 26.15.1; PR #649, 74bea30; Dependabot PR 644 shut), #641 (PR #642, c127646), #651 (card at progress.shyden.co.uk; PR #653, eb4e70e). All shut by hand with evidence comments.
- **#647 in progress** (Shyden 2026-12-18: do it now): branch `647/newest-tools`, PR #652 (head 8741a4d). Versions bumped; unit, lint and types pass locally. Chromium 161 (Playwright 1.66.1) redrew the Extensions button: `chromium-161-extensions-button.png` added and now matches. Still red: on Chromium only, the extension's tile in the menu is not found (run 50270704974, "the extension's tile in its menu: 0"). Next: download `browser-suite-failure` from that run, open a chromium `screen-at-failure.png`, cut a Chromium 161 tile picture (keep the old tile for Chrome and Edge, list both), push, merge when green, shut Dependabot PRs 638 and 645 as superseded, then shut the ticket by hand.
- **#636** reworded 2026-12-18 to call repo-template's reusable workflows at a release tag (Shyden approved).
- Clean-up pass due (~global, last 2026-12-08): not started; local branches checked 2026-12-18, nothing stale.
- No worktrees, stashes, Colima or simulator claims. A background CI waiter (`scratchpad/wait-runs.sh`) dies with the session: re-read the runs instead.

## Waiting on

- **#636** (P1, 13 pts, the CI switch): copies repo-template release **v0.1.0** (tag 26e1adc, immutable; recorded on #636). Blocked by repo-template#292 (open until its last proofs: a Dependabot auto-merge into main, Shyden's "Require lockfile" policy, deleting develop) and shyden.co.uk#1419 (the pilot). repo-template-00 messages when each closes. When steadyhand switches: add it to `~/.claude/one-main-repos.json`; first release is v0.1.0 (versions start at 0).
- **2026-12-10, from repo-template-06:** the rollout order puts steadyhand LAST (shyden.co.uk pilot, playwright-devices, Yawelo Idle, ShyDesk, ShyTalk web, then steadyhand). #636 also needs repo-template#318 (library and extension kinds), which is now P0 and repo-template's next build. #318 was added to #636's `blocked_by:` body. The GitHub "Blocked by" link to #318 was added 2026-12-14. repo-template-06 will report when #292 and #318 land; shyden-co-uk-ea answered 2026-12-11: #1419 is parked with no ETA (low confidence). It waits on repo-template tagging v0.2.0 and v0.3.0 (still at v0.1.0) and comes after its P0s #1420 and #1421. That session will message when #1419 closes. Because the pilot waits on later tags, check at #636's turn which repo-template tag to copy; the v0.1.0 above may be out of date.
- **2026-12-11, from repo-template-ce (relayed, not checked here):** repo-template#318 Part A merged; Part B (the browser-extension kind #636 waits on) is not started, no ETA. v0.2.0 is released without it. From v0.2.0, `scripts/repo-setup.ts` needs `--release-app <our App's ID>` and lets only that App make `v*` tags (repo-template#337), so the parked steadyhand-release App step matters at #636's turn.
- **2026-12-14, repo-template-2a asked about the Chrome Web Store TEST channel for #318 Part B; answered (read-only).** Its plan (repo-template branch `318-extension-kind`, local, relayed not checked here): TEST is a second Unlisted Chrome Web Store item, test and prod both use signed verified uploads, the attested zip on the GitHub pre-release is the pinned build, and a self-test checks the zip is reproducible. The store fee and Edge Add-ons stay with #245 and Shyden. Build starts after repo-template#319 lands (from 2026-12-15); it will message when Part B lands. Its Task B0 findings (verified CRX key with an offline backup, a service account through Workload Identity Federation, the first upload by hand, rollback under a new higher version) are commented on #245 (issuecomment-7685875836); the ACs are unchanged until Shyden rules. repo-template-2a wants the item id once one exists, for a rollback validateOnly measurement. Told it there is no ETA for the store account.
- At #636's turn, Shyden's call: do #612 and #635 close in favour of #636.
- Shyden's auto-mode rule still treats merges into `main` as releases (rewording draft pending); may block main merges after the switch.
- The broker account (POEMS or BIONS) for #242 and #243.

- Audit for Shyden's 2026-12-08 ruling (main PR-only; a main merge never publishes): no gaps, reported to repo-template-00. main: classic protection, PR required, no force push or deletion, enforce_admins on; nothing deploys on a main push; production needs ShydenMcM, v* tags only.
- 2026-12-08 re-read for repo-template-ae: repo is ShydenMcM/steadyhand (not shyden-labs), 0 rulesets, classic protection as above with 12 required checks; gap: merge commits still allowed (squash-only and rulesets land with #636). Steadyhand hosts nothing on Cloudflare (repo-template#328).

## Resume steps

1. `ListAgents`. Read #648's run (above), then #649's red run.
2. #646: Dockerfile change, push, read CI by name; #643: fix from the trace.
3. When both are green: merge #643's fix, then #646, then #642 (`pr-verdict.sh 642`), close tickets by hand after checking.
4. When repo-template messages v0.3.2: start #636 at once.
5. Clean-up pass (`cleanup-done.sh --claim '~global'`).

## Progress page

https://claude.ai/artifact/LQUaFm9jQDeEkdqv8tmmqe (seq 121, version 1797236231-b531, 2026-12-14 15:16 WIB). Public: edits need `shared_live: public` and the title "Steadyhand Road to Release". Use edit_version; no local copy is current.

Progress (`.superpowers/sdd/estimates/progress.py`, re-run 2026-12-14 15:16 WIB, unchanged): EXT first release 24 of 27 stories (89%), 21 points left; 0 closed since 2026-12-05, so no pace-based ETA. Board: 201 of 211 closed, 56 open points (#641 1 pt, #643 5 pts added), #214 unscored.
