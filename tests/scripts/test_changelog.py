"""A release's two change logs (#612, ported from shyden-labs/repo-template#234's
`scripts/changelog.ts`). Two changes for this repository: a squashed commit here may name several
tickets (`(Refs #622, Refs #620)`), and its tickets carry no `## Story` heading, so a ticket's
plain-English line is its story line when it has one and its title otherwise.

A unit test starts no process (#286): `Deps` is stood in for the logic, and `subprocess.run` for
the real dependencies."""

import runpy
import shutil
import subprocess
import sys
from dataclasses import dataclass, field
from pathlib import Path

import changelog
import pytest
from changelog import (
    Deps,
    Ticket,
    build_notes,
    is_release_tag,
    main,
    plain_log,
    previous_tag,
    real_deps,
    story_line,
    technical_log,
    tickets_of,
)
from script_imports import imported_modules


@pytest.mark.parametrize("tag", ["v0.0.0", "v1.2.3", "v10.20.30"])
def test_a_release_tag_is_v_major_minor_patch(tag: str) -> None:
    assert is_release_tag(tag)


@pytest.mark.parametrize(
    "tag", ["1.2.3", "v1.2", "v1.2.3.4", "v01.2.3", "v1.2.3-rc1", "release/1", ""]
)
def test_anything_else_is_not_a_release_tag(tag: str) -> None:
    assert not is_release_tag(tag)


def test_a_release_tag_takes_ascii_digits_alone() -> None:
    """Python's \\d also reads Arabic-Indic and fullwidth digits; JavaScript's, as in the template,
    does not."""
    assert not is_release_tag("v1.1\u0662.3")
    assert not is_release_tag("v1\uff11.2.3")


def test_a_ticket_number_takes_ascii_digits_alone() -> None:
    assert tickets_of("Change (Refs #\u0661\u0662) (#3)") == []


def test_a_subject_names_every_ticket_it_refers_to() -> None:
    subject = "Unit runs keep temporary folders in memory (Refs #622, Refs #620) (#624)"
    assert tickets_of(subject) == [622, 620]


def test_a_single_reference_is_one_ticket() -> None:
    assert tickets_of("smoke-dev checks the extension (Refs #614) (#616)") == [614]


def test_a_pull_request_number_alone_is_no_ticket() -> None:
    assert tickets_of("chore(deps-dev): Bump cross-spawn (#619)") == []


def test_the_story_line_is_the_first_line_under_its_heading() -> None:
    body = "Intro\n\n## Story\n\n  The panel shows today's advice.  \n\n## Acceptance criteria\n"
    assert story_line(body) == "The panel shows today's advice."


@pytest.mark.parametrize(
    "body",
    ["**Why:** no heading here", "## Story\n\n## Acceptance criteria\n", "## Story\n", ""],
)
def test_a_body_without_a_story_line_has_none(body: str) -> None:
    assert story_line(body) is None


def test_the_previous_tag_is_the_highest_release_below_by_version() -> None:
    tags = ["v0.9.0", "v0.10.0", "v0.2.0", "v1.0.0", "not-a-tag", "v0.10.1", ""]
    assert previous_tag(tags, "v0.10.1") == "v0.10.0"


def test_the_first_release_has_no_previous_tag() -> None:
    assert previous_tag(["v1.0.0", "other"], "v1.0.0") is None


def test_the_technical_log_lists_each_commit_with_its_short_sha() -> None:
    log = "0123456789abcdef\tFirst change (Refs #1) (#2)\n\nfedcba9876543210\tSecond (#3)\n"
    assert technical_log(log) == [
        "- First change (Refs #1) (#2) (0123456)",
        "- Second (#3) (fedcba9)",
    ]


def test_the_plain_log_uses_the_story_then_the_title() -> None:
    tickets = {
        1: Ticket(title="Title one", body="## Story\nStory one\n"),
        2: Ticket(title="Title two", body="**Why:** no story"),
    }
    assert plain_log([1, 2, 3], tickets) == [
        "- Story one (#1)",
        "- Title two (#2)",
        "- #3 (its ticket was not found)",
    ]


@dataclass
class StoodIn:
    """`Deps` stood in: git answers by its arguments, and every call is kept."""

    git_answers: dict[tuple[str, ...], str] = field(default_factory=dict)
    known_tickets: dict[int, Ticket] = field(default_factory=dict)
    live: str | None = None
    written: dict[str, str] = field(default_factory=dict)
    lines: list[str] = field(default_factory=list)
    ticket_reads: int = 0

    def deps(self) -> Deps:
        return Deps(
            git=lambda args: self.git_answers[tuple(args)],
            tickets=self.read_tickets,
            latest_live=lambda: self.live,
            write=self.written.__setitem__,
            log=self.lines.append,
        )

    def read_tickets(self) -> dict[int, Ticket]:
        self.ticket_reads += 1
        return self.known_tickets


LOG_FORMAT = "--format=%H%x09%s"


def test_the_notes_hold_both_logs_since_the_previous_release() -> None:
    stood_in = StoodIn(
        git_answers={
            ("log", LOG_FORMAT, "v1.0.0..v1.1.0"): (
                "aaaaaaaaaaaa\tPanel change (Refs #5, Refs #6) (#7)\n"
                "bbbbbbbbbbbb\tAgain (Refs #5) (#8)\n"
            )
        },
        known_tickets={
            5: Ticket(title="Five", body=""),
            6: Ticket(title="Six", body="## Story\nSix story"),
        },
    )
    assert build_notes("v1.1.0", "v1.0.0", stood_in.deps()) == "\n".join(
        [
            "## What changed since v1.0.0",
            "",
            "- Five (#5)",
            "- Six story (#6)",
            "",
            "## Technical change log since v1.0.0",
            "",
            "- Panel change (Refs #5, Refs #6) (#7) (aaaaaaa)",
            "- Again (Refs #5) (#8) (bbbbbbb)",
            "",
        ]
    )


def test_notes_with_no_commit_or_ticket_say_so_and_read_no_tickets() -> None:
    stood_in = StoodIn(git_answers={("log", LOG_FORMAT, "v1.0.0"): ""})
    notes = build_notes("v1.0.0", None, stood_in.deps())
    assert "## What changed since the start\n\n- No ticket changed.\n" in notes
    assert "## Technical change log since the start\n\n- No commit.\n" in notes
    assert stood_in.ticket_reads == 0


def test_pre_counts_from_the_previous_tag_on_the_tag_history() -> None:
    stood_in = StoodIn(
        git_answers={
            ("tag", "--merged", "v1.1.0", "--list", "v*.*.*"): "v1.0.0\nv1.1.0\n",
            ("log", LOG_FORMAT, "v1.0.0..v1.1.0"): "",
        }
    )
    assert main(["pre", "v1.1.0", "notes.md"], stood_in.deps()) == 0
    assert "since v1.0.0" in stood_in.written["notes.md"]
    assert stood_in.lines == ["Change logs for v1.1.0 since v1.0.0 written to notes.md"]


def test_live_counts_from_the_release_live_now() -> None:
    stood_in = StoodIn(git_answers={("log", LOG_FORMAT, "v0.9.0..v1.1.0"): ""}, live="v0.9.0")
    assert main(["live", "v1.1.0", "notes.md"], stood_in.deps()) == 0
    assert "since v0.9.0" in stood_in.written["notes.md"]


def test_live_before_any_release_counts_from_the_start() -> None:
    stood_in = StoodIn(git_answers={("log", LOG_FORMAT, "v1.0.0"): ""})
    assert main(["live", "v1.0.0", "notes.md"], stood_in.deps()) == 0
    assert stood_in.lines == ["Change logs for v1.0.0 since the start written to notes.md"]


@pytest.mark.parametrize(
    "args",
    [[], ["pre", "v1.0.0"], ["pre", "v1.0.0", "a", "b"], ["later", "v1.0.0", "notes.md"]],
)
def test_bad_usage_is_refused_and_writes_nothing(args: list[str]) -> None:
    stood_in = StoodIn()
    assert main(args, stood_in.deps()) == 1
    assert stood_in.written == {}
    assert stood_in.lines == [
        "::error title=Usage::python scripts/changelog.py <pre|live> <vX.Y.Z tag> <notes file>"
    ]


def test_a_tag_that_is_not_a_release_is_refused_and_writes_nothing() -> None:
    stood_in = StoodIn()
    assert main(["pre", "release/1", "notes.md"], stood_in.deps()) == 1
    assert stood_in.written == {}
    assert stood_in.lines == [
        (
            "::error title=Not a release tag::release/1 is not a release tag: "
            "a release is vMAJOR.MINOR.PATCH"
        )
    ]


FAKE = "/stood-in/"


class Processes:
    """`subprocess.run` stood in: answers each call by its leading arguments; every call is kept."""

    def __init__(self, answers: dict[tuple[str, ...], tuple[int, str, str]]) -> None:
        self.answers = answers
        self.calls: list[list[str]] = []

    def run(self, args: list[str], **kwargs: object) -> subprocess.CompletedProcess[str]:
        self.calls.append(list(args))
        assert kwargs == {
            "capture_output": True,
            "text": True,
            "check": False,
            "stdin": subprocess.DEVNULL,
        }
        key = next(k for k in self.answers if tuple(args[: len(k)]) == k)
        code, out, err = self.answers[key]
        return subprocess.CompletedProcess(args, code, out, err)


def stand_in(
    monkeypatch: pytest.MonkeyPatch, answers: dict[tuple[str, ...], tuple[int, str, str]]
) -> Processes:
    processes = Processes(answers)
    monkeypatch.setattr(subprocess, "run", processes.run)
    monkeypatch.setattr(shutil, "which", lambda name: FAKE + name)
    return processes


def test_real_git_runs_the_tool_on_the_path(monkeypatch: pytest.MonkeyPatch) -> None:
    processes = stand_in(monkeypatch, {(FAKE + "git", "tag"): (0, "v1.0.0\n", "")})
    assert real_deps().git(["tag"]) == "v1.0.0\n"
    assert processes.calls == [[FAKE + "git", "tag"]]


def test_a_failing_tool_stops_the_run_naming_it(monkeypatch: pytest.MonkeyPatch) -> None:
    stand_in(monkeypatch, {(FAKE + "git",): (128, "", "fatal: bad revision\n")})
    with pytest.raises(changelog.ToolError, match=r"git log failed \(128\): fatal: bad revision"):
        real_deps().git(["log"])


def test_a_tool_missing_from_the_path_is_named(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(shutil, "which", lambda _name: None)
    with pytest.raises(changelog.ToolError, match="gh is not on the PATH"):
        real_deps().latest_live()


def test_real_tickets_read_every_issue_open_and_closed(monkeypatch: pytest.MonkeyPatch) -> None:
    listed = (
        '[{"number": 5, "title": "Five", "body": "b5"}, {"number": 6, "title": "Six", "body": ""}]'
    )
    processes = stand_in(monkeypatch, {(FAKE + "gh", "issue", "list"): (0, listed, "")})
    assert real_deps().tickets() == {
        5: Ticket(title="Five", body="b5"),
        6: Ticket(title="Six", body=""),
    }
    assert processes.calls == [
        [
            FAKE + "gh",
            "issue",
            "list",
            "--state",
            "all",
            "--limit",
            "100000",
            "--json",
            "number,title,body",
        ]
    ]


def test_the_live_release_is_the_one_marked_latest(monkeypatch: pytest.MonkeyPatch) -> None:
    processes = stand_in(monkeypatch, {(FAKE + "gh", "release", "view"): (0, "v0.9.0\n", "")})
    assert real_deps().latest_live() == "v0.9.0"
    assert processes.calls == [
        [FAKE + "gh", "release", "view", "--json", "tagName", "--jq", ".tagName"]
    ]


def test_no_release_yet_means_none_is_live(monkeypatch: pytest.MonkeyPatch) -> None:
    stand_in(monkeypatch, {(FAKE + "gh", "release", "view"): (1, "", "release not found\n")})
    assert real_deps().latest_live() is None


def test_any_other_release_read_failure_stops_the_run(monkeypatch: pytest.MonkeyPatch) -> None:
    stand_in(
        monkeypatch, {(FAKE + "gh", "release", "view"): (4, "", "HTTP 401: Bad credentials\n")}
    )
    with pytest.raises(changelog.ToolError, match="HTTP 401"):
        real_deps().latest_live()


def test_real_write_and_log(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    deps = real_deps()
    deps.write(str(tmp_path / "notes.md"), "text\n")
    deps.log("a line")
    assert (tmp_path / "notes.md").read_text(encoding="utf-8") == "text\n"
    assert capsys.readouterr().out == "a line\n"


def test_the_command_line_exits_with_mains_code(monkeypatch: pytest.MonkeyPatch) -> None:
    seen: list[list[str]] = []

    def stood_in_main(args: list[str]) -> int:
        seen.append(args)
        return 1

    monkeypatch.setattr(changelog, "main", stood_in_main)
    monkeypatch.setattr(sys, "argv", ["changelog.py", "pre", "v1.0.0", "n.md"])
    with pytest.raises(SystemExit) as stopped:
        changelog.run()
    assert stopped.value.code == 1
    assert seen == [["pre", "v1.0.0", "n.md"]]


SCRIPT = Path(changelog.__file__)


def test_the_script_run_from_the_command_line_exits_with_mains_code(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.setattr(sys, "argv", [str(SCRIPT), "later"])
    with pytest.raises(SystemExit) as stopped:
        runpy.run_path(str(SCRIPT), run_name="__main__")
    assert stopped.value.code == 1
    assert capsys.readouterr().out == f"::error title=Usage::{changelog.USAGE}\n"


def test_the_script_imports_the_standard_library_alone() -> None:
    """deploy-test runs it with `uv run --no-project`, so nothing else is installed."""
    assert imported_modules(SCRIPT) <= set(sys.stdlib_module_names)
