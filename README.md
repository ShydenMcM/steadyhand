# steadyhand

[![Shyden's coding progress](https://progress.shyden.co.uk/card.svg)](https://progress.shyden.co.uk)

Self-hosted, open-source toolkit for building a **dividend income portfolio**, starting with the Indonesia Stock Exchange (IDX).

> steadyhand is example software that you run yourself, on your own account, and you make your own decisions with it. It is not financial advice. You can lose money.

**Progress:** [the road to the first release](https://claude.ai/artifact/LQUaFm9jQDeEkdqv8tmmqe), updated at the end of every work session.

## Status

**Early development, and changing direction.** steadyhand is becoming a Chrome extension: epic #214,
with its approved design in
[`docs/superpowers/specs/2026-10-06-broker-view-extension-design.md`](docs/superpowers/specs/2026-10-06-broker-view-extension-design.md).
The extension's TypeScript workspace, its CI and its dev build are in place in
[`extension/`](extension/). Its advice logic, broker readers and side panel are being built story by
story (#222 to #245), and nothing has been released yet.

The earlier Python packages (the engine library, the IDX rules, the backtester, paper trading and the
command line `steadyhand-idx`) were removed on 2026-12-19 (#636): the extension does not use them, and
git history keeps them. Their design is in
[`docs/superpowers/specs/2026-09-24-steadyhand-core-design.md`](docs/superpowers/specs/2026-09-24-steadyhand-core-design.md).

## What it will be

- **A Chrome extension beside your broker.** You open your broker's web platform as usual. steadyhand
  reads what the page shows and records it on your own machine. In a side panel beside the broker
  tab, it shows what your chosen strategy implies now: which stock to buy or sell, how many lots, at
  what limit price, what it costs and why. It also shows your progress towards an income goal, and
  any risk alerts. Where it lacks a fact, it names the page to open rather than guessing.
- **You place every order yourself**, by hand or with your broker's own automatic-order feature.
  steadyhand never places, changes or cancels an order, and nothing it reads leaves your machine.
- **Seven strategies and one broker to start, in English:** buy-and-hold, monthly-savings,
  dividend-growth, high-yield, ma-trend, momentum-rotation and low-volatility; one broker's web
  platform, with each later broker a reader of its own.
- **Lessons for first-time investors**, written for the extension.
- **Free**, with no ads, broker referral fees or paid tier.

## What it will never be

A hosted service, a signal seller, or anything that touches other people's money. Real orders are placed by you, in your own broker app.

## Dev builds

CI is repo-template's, called at a release from
[`.github/workflows/pull-request.yml`](.github/workflows/pull-request.yml); Dependabot moves it to each new
release. Each pull request's run carries the extension built from it, as the `extension-dev` file: download
it, unzip it twice (GitHub wraps the zip in one of its own) and load the folder unpacked. The test and live
releases are still to come (#636). There is no hosted dev site, because steadyhand is [never a hosted service](#what-it-will-never-be). For the same
reason, the rule that gives each Shyden product its own Cloudflare accounts, with test and dev
front doors, does not apply here (Shyden, 2026-10-29).

## Setting up a clone

Run these once, from the repository root, after cloning:

```sh
(cd extension && npm ci)
```

The install also sets up the pre-commit hook (`extension/.husky/`), which formats and lints the staged
files under `extension/`. Nothing runs on push: run the unit suite by hand before each push
(`npm run test:coverage` in `extension/`); CI runs every suite on the pull request.

Node is pinned to one exact release, in the one-line `docker/node/Dockerfile`
(`FROM node:x.y.z`). Every CI job reads it before `actions/setup-node`, and a line in any other
form fails the job. Dependabot's `docker` entry opens a pull request for each new release within
the major. A new major moves by hand, with `@types/node`, through the
`aligning-versions-across-projects` skill.

The testing rules are kept simple (Shyden, 2026-10-30):

- Every unit test runs in under 1 s, the runner's timeout, set in one place for each workspace
  (the unit project in `extension/vitest.config.ts`). A unit
  test starts no process and opens no connection.
- A guard is a plain test that checks a rule across the code. Watch it fail once when you write it.
- Coverage: the extension's unit and guards runs each fail under 100%.

## Contributing

Found a bug? Report it through the
[bug report form](https://github.com/ShydenMcM/steadyhand/issues/new?template=bug.yml): a few set
questions, with room for screenshots and videos.

Every sentence a report says beyond its figures, and every figure it shows, carries a stable key,
and each key is explained by exactly one lesson in `extension/packages/shell/lessons/`. A pull
request that adds a note key or a term key must add its lesson in the same pull request: CI fails
until it does. A lesson that states an IDX rule value copies it from a research document under
`docs/research/` and names that document in its `sources`.

steadyhand runs the versions every Shyden Labs project runs, the newest any of them uses. The
extension needs Chrome 119 or later (`MINIMUM_CHROME` in `extension/build.ts`, which says why).

## Licence

[Apache-2.0](LICENSE)
