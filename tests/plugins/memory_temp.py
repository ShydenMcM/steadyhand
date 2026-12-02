"""Stub for #622's red phase: the tests import these names before the code exists."""

from pathlib import Path


def memory_folder(mounts: Path = Path("/proc/self/mounts")) -> Path | None:
    raise NotImplementedError


def basetemp(memory: Path | None) -> Path | None:
    raise NotImplementedError


def remove(folder: Path) -> None:
    raise NotImplementedError
