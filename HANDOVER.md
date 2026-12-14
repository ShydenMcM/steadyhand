# Handover: steadyhand

**Updated:** 2026-12-14 15:16 WIB, before a laptop shutdown. Current state only. Older content: `git show d66c859:HANDOVER.md`, and closed handover PR #562.

**FREEZE (Shyden, 2026-12-07):** start NO new work, product or CI, until the new CI is handed over from repo-template and #636 is unblocked. A P0 security fix that can't wait goes to Shyden first. Parked: Dependabot #632 (unchecked, not merged), #612, #635, the steadyhand-release App key step.

**Direction (#214):** a TypeScript Chrome extension reading the user's broker page. The broker readers (#242, #243) and the release (#245) wait on the broker account; #245 also waits on Shyden approving the Chrome Web Store fee.

## State

- This file is committed on branch `docs/handover-2026-12-08` (pushed; no PR, so no CI). The main checkout is left on that branch. `develop` and `main` match origin (develop d66c859). Run `git switch develop` before any ticket work.
- `240/slip-backup-2026-11-07` deleted 2026-12-10 (30 days passed; tip c4a8055 in `.superpowers/sdd/backup-240-tip-2026-12-10.txt`). Clean-up pass recorded 2026-12-10 (next due 2026-12-17).
- 2026-12-12: the shutdown commit is pushed (the four Finder `.DS_Store` files were deleted; pre-push refused them). One docs ticket taken at the Hands-On session's request (shyden-labs/hands-on#5, Shyden approved for every project): #641, the player card under the README title, PR #642 into develop (branch `641/readme-player-card`, head d9556dd, read from git). Judged outside the freeze (docs, not product or CI); tell Shyden if that is wrong. CI result: red only on Edge: 4 browser journeys time out on Edge 159.0.4402.55 (2026-12-10 passed on Edge 158, same runner image). Filed #643 (P0, 5 pts, cause unproven); #641 is blocked by it, Shyden ruled 2026-12-12: #643 WAITS for the new CI (#636); every PR stays red on Edge until then. Hands-On has been told the merge is delayed. Shyden chose fully auto (2026-12-12). With his OK ("you can do it"), GitHub "Blocked by" links were added and read back 2026-12-14: #636 by repo-template#292, #318 and shyden.co.uk#1419; #641 by #643; #643 by #636. Dependabot #632 is closed (not by this session). Blockers #292, #318 and #1419 were all still open at 2026-12-12.
- No worktrees, stashes, background jobs, Colima or simulator claims. Nothing DEAD.
- New global rule (2026-12-08): a new branch is made with `git switch -c` in this checkout; no `git worktree add`.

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

1. `ListAgents`; read messages from repo-template-ce and shyden-co-uk-ea (#292, #318, #1419 closed?). At #636's turn: check whether the new CI's browser suite still fails on Edge (#643); fix it test-first if so. Then PR #642: merge develop in, `~/.claude/scripts/pr-verdict.sh 642`; when every required check passed on its head, squash-merge, close #641 by hand after checking line 3 of README on develop, delete the branch, and message hands-on-9c (or the Hands-On session) that it landed.
2. `git switch develop`. If the handover branch is no longer needed, merge it via a one-commit docs PR or delete it once develop carries a newer handover.
3. When #636 unblocks: read #636 and the design (repo-template `docs/superpowers/specs/2026-12-07-ci-and-environments-design.md`), ask Shyden about #612/#635, then copy from tag v0.1.0, tests red first.
4. Dependabot #632: after the switch, or close it in favour of a fresh run.

## Progress page

https://claude.ai/artifact/LQUaFm9jQDeEkdqv8tmmqe (seq 121, version 1797236231-b531, 2026-12-14 15:16 WIB). Public: edits need `shared_live: public` and the title "Steadyhand Road to Release". Use edit_version; no local copy is current.

Progress (`.superpowers/sdd/estimates/progress.py`, re-run 2026-12-14 15:16 WIB, unchanged): EXT first release 24 of 27 stories (89%), 21 points left; 0 closed since 2026-12-05, so no pace-based ETA. Board: 201 of 211 closed, 56 open points (#641 1 pt, #643 5 pts added), #214 unscored.
