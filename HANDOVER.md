# Handover: steadyhand

**Updated:** 2026-12-18 20:03 WIB, session steadyhand-5c close-out, fully auto. Current state only. Older content: `git show f2a38ad:HANDOVER.md`.

**FREEZE (Shyden, 2026-12-07)** still holds for new work until the new CI (#636). Lifted on 2026-12-18 for #643, #646, #647 (follow-ups #651, #654, #656), #657 (Shyden: "Yes, take #657") and PR 637 as #659 (Shyden: "Update and merge"). repo-template-6e: when it messages that v0.3.2 is out, implement #636 at once. Checked 2026-12-18: latest repo-template release v0.3.1; repo-template#318 and #361 open.

**Direction (#214):** a TypeScript Chrome extension reading the user's broker page. The broker readers (#242, #243) and the release (#245) wait on the broker account; #245 also waits on the Chrome Web Store developer account (Shyden registers it; tell repo-template-6e when it is open).

## State

- develop = origin/develop (79171189, setup-uv 10.4.2). This file is on `docs/handover-2026-12-08` (develop merged in).
- **#659 done**: PR 637 merged green on head 13a23877, shut by hand with evidence.
- **#657 (P0, In Progress)**: PR #660 (`657/panel-risk-limits`, base develop): `shippedTables()` reads the rule files once. Cause measured: a CPU profile put 45% of the slowest panel test in re-parsing the holiday calendar on every redraw. Red test 3a1ef5f, fix 0063ece, develop merged in (34d3001). Local gate green (lint, format, types, unit 4362 with coverage). A/B at load ~11: panel files 7.2–9.0 s → 0.6–1.1 s. AC1 reworded with Shyden's approval (cause measured and margin shown, not a replay). Evidence: `.superpowers/sdd/657/notes.md`.
- Board: #635 Priority set P1, #657 set P0 (a defect, filed P3 by mistake).
- Clean-up pass done 2026-12-18: 8 expired backups removed.

## Jobs at close-out (DEAD after /clear)

- The waiter on PR #660's CI dies with the session: re-run `~/.claude/scripts/pr-verdict.sh 660`.

## Resume steps

1. `ListAgents`; read messages from repo-template-6e.
2. `~/.claude/scripts/pr-verdict.sh 660`. When every required check is green on its head (and it is up to date), squash-merge it; then comment on #657 with each AC's evidence from `.superpowers/sdd/657/notes.md` (AC1 profile and A/B, AC2 red test + fix, no raised limit, no retry), shut #657 by hand and delete the branch locally.
3. When repo-template sends the #636 steps: #636 at once, tests red first; ask Shyden about #612/#635 then.
4. Otherwise nothing is unfrozen: ask Shyden.

## Progress page

https://claude.ai/artifact/LQUaFm9jQDeEkdqv8tmmqe (public: edits need `shared_live: public` and the title "Steadyhand Road to Release"; use edit_version).

Progress (`.superpowers/sdd/estimates/progress.py`, 2026-12-18 20:03 WIB): EXT first release 24 of 27 stories (89%), 21 points left; 0 EXT stories closed in 7 days, so no pace-based ETA (the three left wait on the broker and store accounts). Board: 209 of 218 closed, 52 open points; 8 items / 17 points closed since 2026-12-11.
