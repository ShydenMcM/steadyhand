"""A release tag deploys TEST (#612; shyden-labs/repo-template#234; Shyden 2026-11-29, global
CLAUDE.md "One release process, every project"). Steadyhand hosts nothing, so its TEST is the
tag's GitHub pre-release: the extension zip built from the tagged develop commit, its provenance
attested and verified, with both change logs since the previous release (scripts/changelog.py).

Every pull request rehearses the whole workflow on its own commit, as deploy-dev does (#384): it
tags develop locally, builds and attests the zip, and publishes nothing."""

import shlex
from pathlib import Path
from typing import Any

from ci_workflow import parse

ROOT = Path(__file__).resolve().parents[2]
WORKFLOW_PATH = ROOT / ".github/workflows/deploy-test.yml"
REHEARSAL = "github.event_name == 'pull_request'"


def workflow() -> dict[str | bool, Any]:
    """The workflow, read per test so its absence fails each test by name."""
    assert WORKFLOW_PATH.is_file(), WORKFLOW_PATH
    found: dict[str | bool, Any] = parse(WORKFLOW_PATH.read_text(encoding="utf-8"))
    return found


def job(name: str) -> dict[str, Any]:
    jobs: dict[str, dict[str, Any]] = workflow()["jobs"]
    assert name in jobs, sorted(jobs)
    found: dict[str, Any] = jobs[name]
    return found


def step(job_name: str, name: str) -> dict[str, Any]:
    found: list[dict[str, Any]] = [s for s in job(job_name)["steps"] if s.get("name") == name]
    assert len(found) == 1, (name, found)
    return found[0]


def names(job_name: str) -> list[str | None]:
    return [s.get("name") for s in job(job_name)["steps"]]


def test_a_release_tag_deploys_and_every_pull_request_rehearses() -> None:
    # PyYAML reads the bare key `on` as the boolean True.
    assert workflow()[True] == {"push": {"tags": ["v*.*.*"]}, "pull_request": None}


def test_the_workflow_grants_nothing_by_default() -> None:
    assert workflow()["permissions"] == {}


def test_a_newer_tag_waits_for_the_running_deploy_and_each_rehearsal_has_its_own_group() -> None:
    assert workflow()["concurrency"] == {
        "group": (
            "${{ github.event_name == 'pull_request'"
            " && format('deploy-test-rehearsal-{0}', github.event.pull_request.number)"
            " || 'deploy-test' }}"
        ),
        "cancel-in-progress": False,
    }


def test_the_deploy_uses_test_and_a_rehearsal_uses_an_environment_holding_nothing() -> None:
    deploy = job("deploy-test")
    assert deploy["environment"] == f"${{{{ {REHEARSAL} && 'test-rehearsal' || 'test' }}}}"
    assert deploy["permissions"] == {
        "contents": "read",
        "issues": "read",
        "id-token": "write",
        "attestations": "write",
    }
    assert deploy["outputs"] == {"tag": "${{ steps.tag.outputs.tag }}"}


def test_the_checkout_holds_every_tag_and_no_credential() -> None:
    checkout = job("deploy-test")["steps"][0]
    assert checkout["uses"].startswith("actions/checkout@")
    assert checkout["with"] == {"fetch-depth": 0, "persist-credentials": False}


def test_a_rehearsal_names_two_local_releases_over_develop() -> None:
    named = step("deploy-test", "Name the release")
    assert named["id"] == "tag"
    assert named["env"] == {"REHEARSAL": f"${{{{ {REHEARSAL} }}}}", "TAG": "${{ github.ref_name }}"}
    lines = [line.strip() for line in named["run"].splitlines()]
    assert lines == [
        'if [ "$REHEARSAL" = true ]; then',
        "git tag -f v0.0.0 origin/develop~5",
        "git tag -f v0.0.1 origin/develop",
        "TAG=v0.0.1",
        "fi",
        'echo "tag=$TAG" >> "$GITHUB_OUTPUT"',
    ]


def test_a_tag_off_develop_is_refused_before_anything_is_built() -> None:
    refused = step("deploy-test", "Refuse a tag that is not on develop")
    assert refused["env"] == {"TAG": "${{ steps.tag.outputs.tag }}"}
    assert 'git merge-base --is-ancestor "$TAG^{commit}" origin/develop' in refused["run"]
    assert "exit 1" in refused["run"]
    order = names("deploy-test")
    assert order.index("Refuse a tag that is not on develop") < order.index("Build the change logs")
    assert order.index("Build the change logs") < order.index("Zip the built extension")


def test_the_change_logs_count_from_the_previous_release_with_the_runs_own_token() -> None:
    notes = step("deploy-test", "Build the change logs")
    assert notes["env"] == {
        "GH_TOKEN": "${{ github.token }}",
        "TAG": "${{ steps.tag.outputs.tag }}",
    }
    assert shlex.split(notes["run"]) == [
        "uv",
        "run",
        "--no-project",
        "scripts/changelog.py",
        "pre",
        "$TAG",
        "${RUNNER_TEMP}/release-notes.md",
    ]
    uv = [
        s
        for s in job("deploy-test")["steps"]
        if s.get("uses", "").startswith("astral-sh/setup-uv@")
    ]
    assert [s["with"] for s in uv] == [{"version": "${{ env.UV_VERSION }}", "enable-cache": True}]
    assert workflow()["env"] == {
        "UV_VERSION": parse((ROOT / ".github/workflows/ci.yml").read_text())["env"]["UV_VERSION"]
    }


def test_the_zip_is_built_from_a_clean_install_and_named_for_the_tag() -> None:
    steps = job("deploy-test")["steps"]
    runs = [s.get("run") for s in steps if s.get("working-directory") == "extension"]
    assert runs == ["npm ci --ignore-scripts", "npm run build"]
    zipped = step("deploy-test", "Zip the built extension")
    assert zipped["id"] == "zip"
    assert zipped["working-directory"] == "extension/dist"
    assert zipped["env"] == {
        "ZIP": "${{ runner.temp }}/steadyhand-extension-${{ steps.tag.outputs.tag }}.zip"
    }
    assert 'zip -X -r -q "${ZIP}" .' in zipped["run"]


def test_the_zip_is_attested_then_verified_as_this_workflow_on_the_runs_own_ref() -> None:
    attest = step("deploy-test", "Attest the zip's build provenance")
    assert attest["uses"].startswith("actions/attest@")
    assert attest["with"] == {"subject-path": "${{ steps.zip.outputs.path }}"}
    verify = step("deploy-test", "Verify the attestation")
    assert verify["env"] == {
        "GH_TOKEN": "${{ github.token }}",
        "ZIP": "${{ steps.zip.outputs.path }}",
    }
    lines = verify["run"].splitlines()
    assert shlex.split(lines[0]) == [
        "gh",
        "attestation",
        "verify",
        "${ZIP}",
        "--repo",
        "${GITHUB_REPOSITORY}",
        "--signer-workflow",
        "${GITHUB_REPOSITORY}/.github/workflows/deploy-test.yml",
        "--source-ref",
        "${GITHUB_REF}",
        "--format",
        "json",
        ">",
        "${RUNNER_TEMP}/verified.json",
    ]
    assert lines[1] == 'read -r digest _ < <(sha256sum "${ZIP}")'
    assert "any(.[].verificationResult.statement.subject[]; .digest.sha256 == $digest)" in lines[2]
    order = names("deploy-test")
    assert order.index("Zip the built extension") < order.index("Attest the zip's build provenance")
    assert order.index("Attest the zip's build provenance") < order.index("Verify the attestation")


def test_the_verified_zip_and_the_change_logs_are_kept_for_the_pre_release() -> None:
    kept = step("deploy-test", "Keep the release")
    assert kept["uses"].startswith("actions/upload-artifact@")
    assert kept["with"] == {
        "name": "release",
        "path": "${{ steps.zip.outputs.path }}\n${{ runner.temp }}/release-notes.md\n",
        "if-no-files-found": "error",
    }
    assert names("deploy-test")[-1] == "Keep the release"


def test_only_the_pre_release_job_writes_and_only_after_the_deploy() -> None:
    release = job("pre-release")
    assert release["needs"] == "deploy-test"
    assert release["permissions"] == {"contents": "write"}
    downloaded = release["steps"][0]
    assert downloaded["uses"].startswith("actions/download-artifact@")
    assert downloaded["with"] == {"name": "release", "path": "release"}


def test_the_pre_release_holds_the_zip_and_both_change_logs_and_a_rehearsal_publishes_nothing() -> (
    None
):
    made = step("pre-release", "Make the pre-release")
    assert made["env"] == {
        "GH_TOKEN": "${{ github.token }}",
        "GH_REPO": "${{ github.repository }}",
        "REHEARSAL": f"${{{{ {REHEARSAL} }}}}",
        "TAG": "${{ needs.deploy-test.outputs.tag }}",
    }
    lines = [line.strip() for line in made["run"].splitlines()]
    command = (
        'gh release create "$TAG" --verify-tag --prerelease --title "$TAG"'
        ' --notes-file release/release-notes.md "release/steadyhand-extension-$TAG.zip"'
    )
    assert lines == [
        'if [ "$REHEARSAL" = true ]; then',
        f"echo 'Rehearsal, so not run:' {command}",
        "exit 0",
        "fi",
        command,
    ]
