"""CI keeps what it downloads between runs and still takes newer versions (#610; global rule
2026-11-26, Shyden's choice 2026-11-29: cache everything the rule names).

Every job that installs with apt points apt's download folder at a cache restored under the
runner image's version and its package list, so a new image misses and apt still takes whatever
newer version the image's index names. Playwright's Chromium is restored under the locked
@playwright/test version; Chrome and Edge stable come from their source every run. No job that
restores a cache holds a secret or a write permission."""

import json
from typing import Any

import pytest
from ci_workflow import ci

CACHE = "actions/cache@55cc8345863c7cc4c66a329aec7e433d2d1c52a9"
# The packages alone: apt's lock and partial folder are root's and unreadable to the cache.
APT_ARCHIVES = "~/.cache/apt-archives/*.deb"
IMAGE_RUN = 'echo "version=${ImageOS}-${ImageVersion}" >> "$GITHUB_OUTPUT"\n'
APT_SETUP = (
    'mkdir -p "$HOME/.cache/apt-archives/partial"\n'
    'printf \'Dir::Cache::Archives "%s/.cache/apt-archives/";\\n'
    'APT::Keep-Downloaded-Packages "true";\\n\' "$HOME" |'
    " sudo tee /etc/apt/apt.conf.d/90-ci-cache\n"
)
PLAYWRIGHT_RUN = (
    "version=$(node -p 'require(\"@playwright/test/package.json\").version')\n"
    'echo "version=$version" >> "$GITHUB_OUTPUT"\n'
)
# Each apt job's packages, named in its key: a new package misses the cache.
APT_KEYS = {
    "integration": "apt-${{ steps.image.outputs.version }}-zsh",
    "extension-integration": (
        "apt-${{ steps.image.outputs.version }}-playwright-${{ steps.playwright.outputs.version }}"
        "-xvfb-openbox-xdotool-imagemagick"
    ),
    "smoke-dev": (
        "apt-${{ steps.image.outputs.version }}-playwright-${{ steps.playwright.outputs.version }}"
    ),
}
# Each job that installs Playwright's browsers restores its Chromium first.
PLAYWRIGHT_JOBS = ["extension-integration", "smoke-dev"]


def jobs() -> dict[str, dict[str, Any]]:
    found: dict[str, dict[str, Any]] = ci()["jobs"]
    return found


def steps(job: str) -> list[dict[str, Any]]:
    found: list[dict[str, Any]] = jobs()[job]["steps"]
    return found


def installs_with_apt(step: dict[str, Any]) -> bool:
    run = step.get("run") or ""
    return "apt-get install" in run or "--with-deps" in run


def index(job: str, predicate: Any) -> int:  # noqa: ANN401 - a step predicate
    found = [n for n, step in enumerate(steps(job)) if predicate(step)]
    assert len(found) == 1, (job, found)
    return found[0]


def test_the_jobs_that_install_with_apt_are_the_ones_keyed() -> None:
    apt_jobs = {name for name in jobs() if any(installs_with_apt(s) for s in steps(name))}
    assert apt_jobs == set(APT_KEYS)


def test_each_apt_job_restores_its_downloads_before_any_install() -> None:
    for job, key in APT_KEYS.items():
        image = index(job, lambda s: s.get("id") == "image")
        assert steps(job)[image]["run"] == IMAGE_RUN
        cached = index(job, lambda s, k=key: s.get("with", {}).get("key") == k)
        assert steps(job)[cached]["uses"] == CACHE, steps(job)[cached]
        assert steps(job)[cached]["with"]["path"] == APT_ARCHIVES
        setup = index(job, lambda s: s.get("run") == APT_SETUP)
        first_install = min(n for n, s in enumerate(steps(job)) if installs_with_apt(s))
        assert image < cached < setup < first_install, (job, image, cached, setup, first_install)


def test_the_jobs_that_install_playwright_browsers_are_the_ones_cached() -> None:
    installs = {
        name
        for name in jobs()
        if any("playwright install" in (s.get("run") or "") for s in steps(name))
    }
    assert installs == set(PLAYWRIGHT_JOBS)


@pytest.mark.parametrize("job", PLAYWRIGHT_JOBS)
def test_chromium_is_restored_under_the_locked_playwright_version(job: str) -> None:
    version = index(job, lambda s: s.get("id") == "playwright")
    assert steps(job)[version]["run"] == PLAYWRIGHT_RUN
    assert steps(job)[version]["working-directory"] == "extension"
    cached = index(job, lambda s: s.get("with", {}).get("path") == "~/.cache/ms-playwright")
    assert steps(job)[cached]["with"]["key"] == (
        "playwright-${{ steps.playwright.outputs.version }}-${{ runner.os }}-${{ runner.arch }}"
    )
    browsers = index(job, lambda s: "playwright install" in (s.get("run") or ""))
    assert version < cached < browsers


def test_no_job_that_restores_a_cache_holds_a_secret_or_a_write_permission() -> None:
    for name, job in jobs().items():
        if not any(str(s.get("uses", "")).startswith("actions/cache@") for s in job["steps"]):
            continue
        assert "secrets." not in json.dumps(job), name
        assert "environment" not in job, name
        assert set((job.get("permissions") or {}).values()) <= {"read", "none"}, name
