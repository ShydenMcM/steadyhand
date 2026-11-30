"""After develop's deploy, a smoke test proves the zip it kept is healthy (#614).

Shyden's global rule of 2026-11-30: "the smoke test happens after the deploy is completed to
ensure that it is healthy". It is never a check before a merge. Here the deploy is the attested
extension zip that ``deploy-dev`` keeps. ``smoke-dev`` downloads that zip, verifies it is the
attested one, unpacks it and loads it in each browser the extension supports. A pull request
rehearses it with the deploy.
"""

import shlex
from typing import Any

from ci_workflow import ci

JOBS: dict[str, dict[str, Any]] = ci()["jobs"]
ZIP = "${{ runner.temp }}/deployed/steadyhand-extension-${{ github.sha }}.zip"
UNPACKED = "${{ runner.temp }}/deployed-extension"


def smoke() -> dict[str, Any]:
    """The smoke job, looked up per test so its absence fails each test by name."""
    assert "smoke-dev" in JOBS, sorted(JOBS)
    job: dict[str, Any] = JOBS["smoke-dev"]
    return job


def names() -> list[str]:
    return [s.get("name", "") for s in smoke()["steps"]]


def step(name: str) -> dict[str, Any]:
    found: list[dict[str, Any]] = [s for s in smoke()["steps"] if s.get("name") == name]
    assert len(found) == 1, (name, found)
    return found[0]


def test_the_smoke_runs_after_the_deploy_finishes_whenever_the_deploy_runs() -> None:
    assert smoke()["needs"] == ["deploy-dev"]
    assert smoke()["if"] == JOBS["deploy-dev"]["if"]


def test_the_smoke_only_reads() -> None:
    """No secret and no write, so it may restore Playwright's browsers from a cache."""
    assert smoke()["permissions"] == {"contents": "read", "attestations": "read"}
    assert "environment" not in smoke()


def test_the_smoke_downloads_the_zip_the_deploy_kept_as_it_is() -> None:
    """Kept whole: download-artifact unpacks a zip unless told not to (run 46327446102)."""
    download = step("The zip the deploy kept")
    assert download["uses"].startswith("actions/download-artifact@")
    assert download["with"] == {
        "name": "steadyhand-extension-${{ github.sha }}.zip",
        "path": "${{ runner.temp }}/deployed",
        "skip-decompress": True,
    }


def test_the_downloaded_zip_is_verified_as_the_attested_one_before_it_is_unpacked() -> None:
    verify = step("The downloaded zip is the attested one")
    assert verify["env"]["ZIP"] == ZIP
    lines = verify["run"].splitlines()
    assert shlex.split(lines[0]) == [
        "gh",
        "attestation",
        "verify",
        "${ZIP}",
        "--repo",
        "${GITHUB_REPOSITORY}",
        "--signer-workflow",
        "${GITHUB_REPOSITORY}/.github/workflows/ci.yml",
        "--source-ref",
        "${GITHUB_REF}",
        "--format",
        "json",
        ">",
        "${RUNNER_TEMP}/verified.json",
    ]
    assert lines[1] == 'read -r digest _ < <(sha256sum "${ZIP}")'
    assert shlex.split(lines[2]) == [
        "jq",
        "-e",
        "--arg",
        "digest",
        "${digest}",
        "any(.[].verificationResult.statement.subject[]; .digest.sha256 == $digest)",
        "${RUNNER_TEMP}/verified.json",
    ]
    unpack = step("Unpack the zip as a user's browser would load it")
    assert unpack["env"] == {"ZIP": ZIP, "UNPACKED": UNPACKED}
    assert unpack["run"] == 'unzip -q "${ZIP}" -d "${UNPACKED}"\n'
    order = names()
    assert (
        order.index("The zip the deploy kept")
        < order.index("The downloaded zip is the attested one")
        < order.index("Unpack the zip as a user's browser would load it")
    )


def test_the_smoke_test_runs_on_the_unpacked_zip_on_every_supported_browser() -> None:
    install = step("Chromium, Chrome and Edge for the smoke test")
    assert install["run"] == "npx playwright install --with-deps chromium chrome msedge"
    run = step("The smoke test on the deployed zip")
    assert run["working-directory"] == "extension"
    assert run["env"] == {"SMOKE_EXTENSION": UNPACKED}
    assert run["run"] == "npm run test:smoke"
    assert run["timeout-minutes"] == 1
    order = names()
    assert (
        order.index("Unpack the zip as a user's browser would load it")
        < order.index("Chromium, Chrome and Edge for the smoke test")
        < order.index("The smoke test on the deployed zip")
    )


def test_the_smoke_is_fast() -> None:
    assert smoke()["timeout-minutes"] == 5
