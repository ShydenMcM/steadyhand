"""A release's two change logs (#612; ported from shyden-labs/repo-template#234's
`scripts/changelog.ts`; Shyden 2026-11-29, global CLAUDE.md "One release process, every
project"): a technical one, listing each squashed commit since the previous release, and one in
plain English, giving a line for each ticket those commits refer to. `pre` counts from the
previous release tag, for the tag's TEST pre-release; `live` counts from the release that is live
now, for the production release.

    python scripts/changelog.py <pre|live> <vX.Y.Z tag> <notes file>

Two changes from the template, for this repository: a squashed commit here may name several
tickets (`(Refs #622, Refs #620)`), and its tickets carry no `## Story` heading, so a ticket's
plain-English line is its story line when it has one and its title otherwise.

Run by `.github/workflows/deploy-test.yml` with the workflow's own token. A tag that is not
`vX.Y.Z` is refused before anything is written."""

from __future__ import annotations

import json
import re
import shutil
import subprocess
import sys
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path

USAGE = "python scripts/changelog.py <pre|live> <vX.Y.Z tag> <notes file>"
# [0-9], never \d: Python's \d also reads Arabic-Indic and fullwidth digits.
RELEASE_TAG = re.compile(r"v(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)")
REFERENCE = re.compile(r"\bRefs #([0-9]+)\b")
LOG_FORMAT = "--format=%H%x09%s"
ARGUMENTS = 3
NOT_A_RELEASE = "is not a release tag: a release is vMAJOR.MINOR.PATCH"


class ToolError(Exception):
    """A tool this script runs failed, or is not on the PATH."""


@dataclass(frozen=True)
class Ticket:
    title: str
    body: str


@dataclass(frozen=True)
class Deps:
    """What the change logs read and write, stood in by the unit tests."""

    git: Callable[[list[str]], str]
    #: Every ticket, open and closed, by number.
    tickets: Callable[[], dict[int, Ticket]]
    #: The release GitHub marks latest, the one live now, or None before the first.
    latest_live: Callable[[], str | None]
    write: Callable[[str, str], None]
    log: Callable[[str], None]


def is_release_tag(tag: str) -> bool:
    return RELEASE_TAG.fullmatch(tag) is not None


def tickets_of(subject: str) -> list[int]:
    """Every ticket a squashed commit's subject refers to, by its `Refs #N`."""
    return [int(number) for number in REFERENCE.findall(subject)]


def story_line(body: str) -> str | None:
    """The first line under a ticket's `## Story` heading."""
    lines = body.split("\n")
    starts = [i for i, line in enumerate(lines) if line.strip() == "## Story"]
    if not starts:
        return None
    rest = [line for line in lines[starts[0] + 1 :] if line.strip()]
    if not rest or rest[0].startswith("#"):
        return None
    return rest[0].strip()


def _version(tag: str) -> tuple[int, ...]:
    return tuple(int(part) for part in tag[1:].split("."))


def previous_tag(tags: list[str], tag: str) -> str | None:
    """The highest release below `tag` among `tags`, by version."""
    below = [each for each in tags if is_release_tag(each) and _version(each) < _version(tag)]
    return max(below, key=_version, default=None)


def technical_log(log: str) -> list[str]:
    """One line per commit, as `git log --format=%H%x09%s` lists them."""
    lines = []
    for line in filter(None, log.split("\n")):
        sha, _, subject = line.partition("\t")
        lines.append(f"- {subject} ({sha[:7]})")
    return lines


def plain_log(numbers: list[int], tickets: dict[int, Ticket]) -> list[str]:
    lines = []
    for number in numbers:
        ticket = tickets.get(number)
        if ticket is None:
            lines.append(f"- #{number} (its ticket was not found)")
        else:
            lines.append(f"- {story_line(ticket.body) or ticket.title} (#{number})")
    return lines


def build_notes(tag: str, since: str | None, deps: Deps) -> str:
    """Both logs for `tag`, counted from `since`, or from the start when there is none."""
    log = deps.git(["log", LOG_FORMAT, tag if since is None else f"{since}..{tag}"])
    technical = technical_log(log)
    numbers = list(dict.fromkeys(number for line in technical for number in tickets_of(line)))
    plain = plain_log(numbers, deps.tickets()) if numbers else []
    start = since or "the start"
    return "\n".join(
        [
            f"## What changed since {start}",
            "",
            *(plain or ["- No ticket changed."]),
            "",
            f"## Technical change log since {start}",
            "",
            *(technical or ["- No commit."]),
            "",
        ]
    )


def main(args: list[str], deps: Deps | None = None) -> int:
    deps = deps or real_deps()
    if len(args) != ARGUMENTS or args[0] not in ("pre", "live"):
        deps.log(f"::error title=Usage::{USAGE}")
        return 1
    mode, tag, file = args
    if not is_release_tag(tag):
        deps.log(f"::error title=Not a release tag::{tag} {NOT_A_RELEASE}")
        return 1
    if mode == "pre":
        since = previous_tag(
            deps.git(["tag", "--merged", tag, "--list", "v*.*.*"]).split("\n"), tag
        )
    else:
        since = deps.latest_live()
    deps.write(file, build_notes(tag, since, deps))
    deps.log(f"Change logs for {tag} since {since or 'the start'} written to {file}")
    return 0


def _run(tool: str, args: list[str]) -> subprocess.CompletedProcess[str]:
    path = shutil.which(tool)
    if path is None:
        message = f"{tool} is not on the PATH"
        raise ToolError(message)
    return subprocess.run(  # noqa: S603 - git or gh, with arguments this script chooses
        [path, *args], capture_output=True, text=True, check=False, stdin=subprocess.DEVNULL
    )


def _output(tool: str, args: list[str]) -> str:
    done = _run(tool, args)
    if done.returncode != 0:
        message = f"{tool} {' '.join(args)} failed ({done.returncode}): {done.stderr.strip()}"
        raise ToolError(message)
    return done.stdout


def _tickets() -> dict[int, Ticket]:
    listed = _output(
        "gh",
        ["issue", "list", "--state", "all", "--limit", "100000", "--json", "number,title,body"],
    )
    return {
        issue["number"]: Ticket(title=issue["title"], body=issue["body"])
        for issue in json.loads(listed)
    }


def _latest_live() -> str | None:
    done = _run("gh", ["release", "view", "--json", "tagName", "--jq", ".tagName"])
    # gh says this when the repository has no release marked latest yet.
    if done.returncode != 0 and "release not found" in done.stderr:
        return None
    if done.returncode != 0:
        message = f"gh release view failed ({done.returncode}): {done.stderr.strip()}"
        raise ToolError(message)
    return done.stdout.strip()


def _write(file: str, text: str) -> None:
    Path(file).write_text(text, encoding="utf-8")


def real_deps() -> Deps:
    return Deps(
        git=lambda args: _output("git", args),
        tickets=_tickets,
        latest_live=_latest_live,
        write=_write,
        log=print,
    )


def run() -> None:
    sys.exit(main(sys.argv[1:]))


if __name__ == "__main__":
    run()
