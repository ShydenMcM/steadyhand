"""The docs-only fast path is wired into ci.yml so every required check still reports (#218).

``scripts/ci_scope.py`` decides; this guard checks the workflow obeys. Each job that gates a
merge checks out two commits (the merge commit and its parents, for the diff), sets up uv, which
installs the Python ``.python-version`` pins (#382), runs the scope step third on that Python,
and skips every later step on a docs-only verdict, so the job reports success
under its own name instead of being left pending. Deploy jobs (the ones holding an
``environment``) never carry the skip: they always run in full, and so do the jobs that run
after a deploy to prove it healthy (#614).
"""

import re
from pathlib import Path
from typing import Any

import pytest
from ci_workflow import ci

ROOT = Path(__file__).resolve().parents[2]
CI = ROOT / ".github/workflows/ci.yml"
SKIP = "steps.scope.outputs.docs_only != 'true'"
# A step that keeps evidence of a failed step (#503) runs only on failure, and still never on a
# docs-only run: the skip is part of its condition.
SKIP_ON_FAILURE = f"failure() && {SKIP}"


def skips(step: dict[str, Any]) -> bool:
    """The step never runs on a docs-only change: it carries the skip, or is an upload that keeps
    what a failed step left and carries the skip after `failure() &&`."""
    if step.get("if") == SKIP:
        return True
    uploads = str(step.get("uses", "")).startswith("actions/upload-artifact@")
    return uploads and step.get("if") == SKIP_ON_FAILURE


SCOPE_RUN = 'uv run --no-project scripts/ci_scope.py "$EVENT_NAME"'
EVENT = "${{ github.event_name }}"
LOCK = {
    "name": "Lock the docs-only fast path: no later step may read it",
    "if": SKIP,
    "run": "uv run --no-project scripts/lock_fast_path.py",
}
UV_VERSION = "${{ env.UV_VERSION }}"
# The one job-level condition allowed: it never skips the job, so its check always reports.
NEVER_SKIPPED = "${{ !cancelled() }}"

# PyYAML reads the bare key `on` as the boolean True, so a key may be a bool.
WORKFLOW = ci()
JOBS: dict[str, dict[str, Any]] = WORKFLOW["jobs"]
DEPLOYS = sorted(name for name, job in JOBS.items() if "environment" in job)
# A smoke after a deploy (#614) needs the deploy, so it runs in full as the deploy does.
AFTER_DEPLOYS = sorted(
    name for name, job in JOBS.items() if set(job.get("needs") or []) & set(DEPLOYS)
)
GATED = sorted(set(JOBS) - set(DEPLOYS) - set(AFTER_DEPLOYS))


def test_the_gated_and_deploy_jobs_are_the_ones_expected() -> None:
    assert "lint" in GATED
    assert "extension" in GATED
    assert "guards" in GATED
    assert "extension-guards" in GATED
    assert "integration" in GATED
    assert "extension-integration" in GATED
    assert "properties" in GATED
    assert DEPLOYS == ["deploy-dev"]
    assert AFTER_DEPLOYS == ["smoke-dev"]


def test_no_trigger_filters_by_path() -> None:
    """A path filter leaves a required check pending forever; the fast path skips steps instead."""
    triggers: dict[str, Any] = WORKFLOW[True]
    assert set(triggers) == {"pull_request", "push"}
    filtered = [
        f"{event}: {key}"
        for event, spec in triggers.items()
        for key in spec
        if key in {"paths", "paths-ignore"}
    ]
    assert filtered == []


@pytest.mark.parametrize("name", GATED)
def test_a_gated_job_checks_out_the_merge_commit_and_its_parents(name: str) -> None:
    checkout = JOBS[name]["steps"][0]
    assert checkout["uses"].startswith("actions/checkout@")
    assert checkout["with"]["fetch-depth"] == 2


@pytest.mark.parametrize("name", GATED)
def test_a_gated_job_sets_up_uv_second_and_unconditionally(name: str) -> None:
    """The scope and the lock run on the pinned Python, so uv comes before them, docs-only or
    not (#382). It reads uv.lock for its cache key and no fast-path file."""
    setup = JOBS[name]["steps"][1]
    assert setup["uses"].startswith("astral-sh/setup-uv@")
    assert set(setup) == {"uses", "with"}
    assert setup["with"]["version"] == UV_VERSION
    assert set(setup["with"]) <= {"version", "enable-cache"}


@pytest.mark.parametrize("name", GATED)
def test_a_gated_job_runs_the_scope_step_third_and_unconditionally(name: str) -> None:
    scope = JOBS[name]["steps"][2]
    assert scope == {
        "name": "Scope: may this docs-only change skip the rest?",
        "id": "scope",
        "env": {"EVENT_NAME": EVENT},
        "run": SCOPE_RUN,
    }


@pytest.mark.parametrize("name", GATED)
def test_a_gated_job_locks_the_fast_path_before_any_other_step(name: str) -> None:
    """On a full run, every fast-path file is unreadable from the fourth step on, so a reader in
    any language fails by name (#264). Checkout, uv and scope come first: each reads the tree,
    and none a fast-path file."""
    assert JOBS[name]["steps"][3] == LOCK


# The user flag in a `container:`'s Docker options, spelled either way Docker accepts.
USER_FLAG = re.compile(r"(?:^|\s)(?:--user|-u)(?:=|\s+)(\S+)")
ROOT_USERS = frozenset({"0", "root"})


def container_user(container: object) -> str | None:
    """The user a job's ``container:`` runs as, from its options; None when unset, which leaves
    the image's default user (root, for Playwright's image)."""
    options = container.get("options", "") if isinstance(container, dict) else ""
    found = USER_FLAG.search(str(options))
    return found[1] if found else None


def runs_as_root(container: object) -> bool:
    user = container_user(container)
    return user is None or user.split(":")[0] in ROOT_USERS


@pytest.mark.parametrize(
    ("container", "root"),
    [
        pytest.param("mcr.microsoft.com/playwright:v1.55.0-noble", True, id="an-image-alone"),
        pytest.param({"image": "node:24"}, True, id="no-options"),
        pytest.param({"image": "node:24", "options": "--ipc=host --init"}, True, id="no-user"),
        pytest.param(
            {"image": "node:24", "options": "--ulimit nofile=1024"}, True, id="ulimit-is-not-u"
        ),
        pytest.param({"image": "node:24", "options": "--user 0"}, True, id="uid-0"),
        pytest.param({"image": "node:24", "options": "--user root"}, True, id="root-by-name"),
        pytest.param({"image": "node:24", "options": "--user 0:0"}, True, id="uid-0-with-group"),
        pytest.param({"image": "node:24", "options": "--user=1001"}, False, id="user-equals"),
        pytest.param(
            {"image": "node:24", "options": "--ipc=host --user 1001:1001"}, False, id="uid-and-gid"
        ),
        pytest.param({"image": "node:24", "options": "-u pwuser"}, False, id="short-flag-by-name"),
    ],
)
def test_a_container_runs_as_root_unless_its_options_name_another_user(
    container: object, *, root: bool
) -> None:
    assert runs_as_root(container) is root


@pytest.mark.parametrize("name", GATED)
def test_a_gated_job_runs_no_container_as_root(name: str) -> None:
    """The lock is chmod 000, which root ignores, and container images often run as root by
    default (Playwright's does). Least privilege keeps the lock biting (#264)."""
    container = JOBS[name].get("container")
    assert container is None or not runs_as_root(container), (
        f"{name} runs its container as root: give it `options: --user <a non-root uid>`"
    )


@pytest.mark.parametrize("name", GATED)
def test_a_gated_job_reports_and_skips_every_later_step(name: str) -> None:
    job = JOBS[name]
    assert job.get("if", NEVER_SKIPPED) == NEVER_SKIPPED, (
        "a job-level condition would leave its required check skipped"
    )
    later = later_steps(name)
    unguarded = [
        step.get("name", step.get("run", step.get("uses"))) for step in later if not skips(step)
    ]
    assert unguarded == []


def later_steps(name: str) -> list[dict[str, Any]]:
    """The steps after the checkout, uv and the scope step."""
    steps: list[dict[str, Any]] = JOBS[name]["steps"]
    return steps[3:]


def test_the_skip_covers_every_later_step_of_every_gated_job() -> None:
    later = [step for name in GATED for step in later_steps(name)]
    assert later
    assert sum(skips(step) for step in later) == len(later)


@pytest.mark.parametrize("name", DEPLOYS + AFTER_DEPLOYS)
def test_a_deploy_job_always_runs_in_full(name: str) -> None:
    steps = JOBS[name]["steps"]
    scoped = [
        step
        for step in steps
        if step.get("id") == "scope" or SKIP in str(step.get("if")) or step == LOCK
    ]
    assert scoped == []


def test_only_an_upload_may_run_on_failure_with_the_skip() -> None:
    assert skips({"if": SKIP_ON_FAILURE, "uses": "actions/upload-artifact@abc"})
    assert not skips({"if": SKIP_ON_FAILURE, "run": "npm test"})
    assert not skips({"if": "failure()", "uses": "actions/upload-artifact@abc"})
    assert not skips({"if": "always()", "uses": "actions/upload-artifact@abc"})
