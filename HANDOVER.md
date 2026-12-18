# Handover: steadyhand

**Updated:** 2026-12-18 20:15 WIB, session steadyhand-5c close-out, fully auto. Current state only. Older content: `git show f2a38ad:HANDOVER.md`.

**FREEZE (Shyden, 2026-12-07)** still holds for new work until the new CI (#636). Lifted on 2026-12-18 for #643, #646, #647 (follow-ups #651, #654, #656), #657 (Shyden: "Yes, take #657") and PR 637 as #659 (Shyden: "Update and merge"). repo-template-6e: when it messages that v0.3.2 is out, implement #636 at once. Checked 2026-12-18: latest repo-template release v0.3.1; repo-template#318 and #361 open.

**Direction (#214):** a TypeScript Chrome extension reading the user's broker page. The broker readers (#242, #243) and the release (#245) wait on the broker account; #245 also waits on the Chrome Web Store developer account (Shyden registers it; tell repo-template-6e when it is open).

## State

- develop = origin/develop (c7116c2). This file is on `docs/handover-2026-12-08` (develop merged in).
- **#659 done**: PR 637 merged green on head 13a23877, shut by hand with evidence.
- **#657 done**: PR #660 merged (c7116c2): `shippedTables()` reads the rule files once; a profile had put 45% of the slowest panel test in re-parsing the holiday calendar on every redraw. Panel tests ~10x faster at equal load; slowest unit test 924 → 248 ms. Shut by hand with each AC's evidence (AC1 reworded with Shyden's approval).
- Board: #635 Priority set P1, #657 set P0 (a defect, filed P3 by mistake).
- Clean-up pass done 2026-12-18: 8 expired backups removed.

## Resume steps

1. `ListAgents`; read messages from repo-template-6e.
2. When repo-template sends the #636 steps: #636 at once, tests red first; ask Shyden about #612/#635 then.
3. Otherwise nothing is unfrozen: ask Shyden.

## Progress page

https://claude.ai/artifact/LQUaFm9jQDeEkdqv8tmmqe (public: edits need `shared_live: public` and the title "Steadyhand Road to Release"; use edit_version).

Progress (`.superpowers/sdd/estimates/progress.py`, 2026-12-18 20:03 WIB): EXT first release 24 of 27 stories (89%), 21 points left; 0 EXT stories closed in 7 days, so no pace-based ETA (the three left wait on the broker and store accounts). Board: 210 of 218 closed, 50 open points; 9 items / 19 points closed since 2026-12-11.
