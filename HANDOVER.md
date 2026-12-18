# Handover: steadyhand

**Updated:** 2026-12-18 (WIB), mid-session, fully auto. Current state only. Older content: `git show 3610f3c:HANDOVER.md`.

**FREEZE (Shyden, 2026-12-07), lifted for #643 and #646 only** (Shyden 2026-12-18: "yes do what's necessary"): every other new work still waits for the new CI (#636). repo-template-6e (2026-12-18, from Shyden): carry on; when it messages that v0.3.2 is out (after repo-template#390, #382), implement it at once.

**Direction (#214):** a TypeScript Chrome extension reading the user's broker page. The broker readers (#242, #243) and the release (#245) wait on the broker account; #245 also waits on Shyden approving the Chrome Web Store fee.

## State

- **#643** (P0, Edge journeys time out): diagnosis draft PR #648 (branch `643/edge-diagnosis`, never merged). Trace of run 50260582737 (Edge 159.0.4402.70): setup ends at 1.4 s, then no Playwright call until the 30 s timeout, so the stall is in side-panel.ts `lookFor` (the screen search for the Extensions button). Cause (assumed, being measured): Edge 159 redrew its Extensions button (new default theme) so `edge-extensions-button.png` never matches, and `lookFor`/`panelIn` count their 10 s ceiling in 250 ms loop steps, not wall time, so the error and the saved screen never come. Second diagnosis commit (wall-clock ceiling + per-look timing) pushed; its run's `browser-suite-failure` artifact should hold `screen-at-failure.png`. Fix, test-first on a fresh `643/...` branch: wall-clock ceilings (AC3), and a new Edge picture cut from that screen with the pointer away. Then shut the diagnosis PR and delete its branch.
- **#646** (P0, Node 26.13.1 to 26.15.1): draft PR #649, branch `646/node-26-15-1`: red pin test seen failing by name on CI (run of 2026-12-18 08:52Z), then `FROM node:26.15.1` pushed; CI running. Merge waits for #643 (Edge red on every PR). Dependabot PR 644 is superseded: shut it with a comment. #646 and #647 are on the board with Estimates 2 and 3.
- **#647** (P2, other packages) filed; blocked by #643.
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
