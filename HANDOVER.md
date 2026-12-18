# Handover: steadyhand

**Updated:** 2026-12-18 19:31 WIB, session close-out, fully auto. Current state only. Older content: `git show 3610f3c:HANDOVER.md`.

**FREEZE (Shyden, 2026-12-07)** still holds for new work until the new CI (#636). Shyden lifted it on 2026-12-18 for #643, #646 and #647 only (the follow-ups #651, #654 and #656 came out of those). repo-template-6e (from Shyden): when it messages that v0.3.2 is out (after repo-template#390, #382), implement #636 at once.

**Direction (#214):** a TypeScript Chrome extension reading the user's broker page. The broker readers (#242, #243) and the release (#245) wait on the broker account; #245 also waits on the Chrome Web Store developer account (Shyden approved the US$5 fee in repo-template's session, 2026-12-17; he registers it himself; tell repo-template-6e when it is open).

## State

- develop = origin/develop (915be53). This file is on `docs/handover-2026-12-08` (develop merged in). Only branches: develop, main, this one. No worktrees, stashes, Colima, simulators or background jobs.
- **Done 2026-12-18, each merged green and shut by hand with evidence:** #643 (Edge 159 button re-cut, timer-based screen ceilings, PR #650), #646 (Node 26.15.1, PR #649), #641 (player card, PR #642), #651 (card at progress.shyden.co.uk, PR #653), #647 (newest setup-node, Playwright 1.66.1 with Chromium 161's button and menu tile, playwright-devices, @types/node, eslint, typescript-eslint, vite; PR #652), #654 (rest of Dependabot 645, PR #655), #656 (fast-check 5; unused amaro and ast-v8-to-istanbul removed; PR #658). Dependabot PRs 638, 644, 645 shut as superseded. #636 reworded to reusable workflows (Shyden approved).
- **Open, frozen:** #657 (P3, 2 pts): a panel.test.ts unit test failed once in a full local run under load, error text not kept; cause unknown. TypeScript 7 stays held (#350).
- Clean-up pass ~global recorded 2026-12-18 (nothing removed).

## Waiting on

- **#636** (P1, 13 pts, the CI switch): calls repo-template's reusable workflows at a release tag (repo-template#361, Shyden 2026-12-18). Waits on repo-template#318 (extension kind, B4/B6 left) and #361; repo-template#292 is closed. When steadyhand switches: add it to `~/.claude/one-main-repos.json`; first release v0.1.0; the steadyhand-release App step (`--release-app`, repo-template#337) is needed then.
- At #636's turn, Shyden's call: do #612 and #635 close in favour of #636.
- Shyden's auto-mode rule still treats merges into `main` as releases (rewording draft pending); may block main merges after the switch.
- The broker account (POEMS or BIONS) for #242 and #243; the Chrome Web Store account for #245.
- Steadyhand hosts nothing on Cloudflare (no `cf` move needed, checked 2026-12-17).

## Resume steps

1. `ListAgents`; read messages from repo-template-6e (v0.3.2 and #318/#361 steps) and hands-on-a7.
2. When repo-template sends the steps: #636 at once (call repo-template's reusable workflows at the release tag), tests red first. Ask Shyden about #612/#635 at that turn.
3. When Shyden says the Chrome Web Store account is open: tell repo-template-6e, then the listing (#245).
4. Otherwise nothing is unfrozen: ask Shyden before taking #657.

## Progress page

https://claude.ai/artifact/LQUaFm9jQDeEkdqv8tmmqe (seq 122, version 1797597119-eab3, 2026-12-18 19:31 WIB). Public: edits need `shared_live: public` and the title "Steadyhand Road to Release". Use edit_version; no local copy is current.

Progress (`.superpowers/sdd/estimates/progress.py`, 2026-12-18 19:31 WIB): EXT first release 24 of 27 stories (89%), 21 points left; 0 EXT stories closed in 7 days, so no pace-based ETA (the three left wait on the broker account and the store account). Board: 208 of 217 closed, 52 open points, 7 items / 16 points closed since 2026-12-11; #214 (epic) unscored.
