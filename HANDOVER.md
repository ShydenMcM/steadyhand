# Handover: steadyhand

**Updated:** 2026-12-18 2026-12-18 ~20:10 WIB, session steadyhand-5c, fully auto. Current state only. Older content: `git show f2a38ad:HANDOVER.md`.

**FREEZE (Shyden, 2026-12-07)** still holds for new work until the new CI (#636). Lifted on 2026-12-18 for #643, #646, #647 (follow-ups #651, #654, #656), then the same day for #657 (Shyden: "Yes, take #657") and for PR 637 as #659 (Shyden: "Update and merge"). repo-template-6e: when it messages that v0.3.2 is out (after repo-template#390, #382), implement #636 at once. Checked 2026-12-18: latest repo-template release v0.3.1; repo-template#318 and #361 open.

**Direction (#214):** a TypeScript Chrome extension reading the user's broker page. The broker readers (#242, #243) and the release (#245) wait on the broker account; #245 also waits on the Chrome Web Store developer account (Shyden registers it; tell repo-template-6e when it is open).

## State

- develop = origin/develop (915be53). Branches: develop, main, `docs/handover-2026-12-08` (this file), `657/panel-risk-limits` (local, from 915be53, no commits yet). Remote: those plus Dependabot's PR 637 branch.
- **#659 (P2, 1 pt)**: PR 637 (setup-uv 10.4.0 → 10.4.2). `@dependabot rebase` asked; merge when every check is green on the new head (pr-verdict.sh 637), then shut #659 by hand with the evidence.
- **#657 (now P0: a defect; it was filed P3 by mistake, corrected on board and ticket)**: in progress. Notes: `.superpowers/sdd/657/notes.md`. Measured: three full unit runs at load 11 to 16 all passed (4361); the target test took 312, 321 and 489 ms. But other panel tests reach 850 to 924 ms against the 1 s limit (strategy saved, deposits and withdrawals, side-panel start), so the defect is the panel suite's margin, not one test. Each test redraws the whole panel 3 to 5 times (open, each snapshot, each save).
- Board: #635 had no Priority (set P1, per its text); #657 none (set P0).
- Clean-up pass done 2026-12-18 (`cleanup-done.sh steadyhand`): 8 expired backups removed; the "stale" remote branches were already gone on GitHub.

## Waiting on

- **#636** (P1, 13 pts): repo-template's reusable workflows at a release tag. Waits on repo-template#318, #361 and v0.3.2. When steadyhand switches: add it to `~/.claude/one-main-repos.json`; first release v0.1.0; the steadyhand-release App step is needed then. At its turn, ask Shyden whether #612 and #635 close in favour of #636.
- The broker account (POEMS or BIONS) for #242/#243; the Chrome Web Store account for #245.

## Jobs at close-out (DEAD after /clear)

- Waiter on PR 637 (local): dies with the session; re-run `~/.claude/scripts/pr-verdict.sh 637`. Last read: head 13a23877, every required check green except integration (running) and coverage (not yet reported).
- #657 loaded run (local, queued on the test lock): dies with the session; re-run by step 3.

## Resume steps

1. `ListAgents`; read messages from repo-template-6e.
2. PR 637: `~/.claude/scripts/pr-verdict.sh 637`; merge when green on its head, shut #659.
3. #657: reproduce under load (scratchpad script `load657.sh` is gone after a reboot: run the full unit suite while two loops run panel.test.ts), keep the timeout text, profile one redraw, fix test-first (no raised limit, no retry).

## Progress page

https://claude.ai/artifact/LQUaFm9jQDeEkdqv8tmmqe. Public: edits need `shared_live: public` and the title "Steadyhand Road to Release". Use edit_version.

Progress (`.superpowers/sdd/estimates/progress.py`, 2026-12-18): EXT first release 24 of 27 stories (89%), 21 points left; 0 EXT stories closed in 7 days, so no pace-based ETA. Board: 208 of 218 closed, 53 open points (#659 added).
