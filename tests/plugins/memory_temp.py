"""A unit run keeps pytest's temporary folders in memory where the system has an in-memory
filesystem (#622).

On a CI runner, ``tests/cli/test_backtest_command.py`` once took more than the 1 s unit limit
inside ``os.replace``, renaming a report over the one the run before wrote (PR #621). The runner's
``/tmp`` is ext4; a probe there measured renames over an existing file with a heavy tail (up to
9.6 ms, against 0.2 ms onto a new name) and did not reproduce the 1 s (PR #623). Unit tests check
what a file holds and its mode, never how a disk behaves, so a unit run puts its folders on the
first writable ``tmpfs`` mount, where nothing waits on a disk. Shipped code is unchanged. A system
with no mount table (macOS) keeps pytest's own folder.

``tests/conftest.py`` sets this for a unit run only, before pytest makes its temporary folders.
"""

import os
import shutil
import tempfile
from pathlib import Path

MOUNTS = Path("/proc/self/mounts")
IN_MEMORY = "tmpfs"


def memory_folder(mounts: Path = MOUNTS) -> Path | None:
    """The first in-memory mount this process may write to, read from *mounts*, or ``None``."""
    if not mounts.is_file():
        return None
    for line in mounts.read_text(encoding="utf-8").splitlines():
        _device, point, kind, *_options = line.split()
        if kind == IN_MEMORY and os.access(point, os.W_OK):
            return Path(point)
    return None


def basetemp(memory: Path | None) -> Path | None:
    """A new folder for this run's temporary folders inside *memory*, or ``None`` without one."""
    if memory is None:
        return None
    return Path(tempfile.mkdtemp(dir=memory, prefix="steadyhand-pytest-"))


def remove(folder: Path) -> None:
    """Remove *folder* and everything in it, once the run has ended."""
    shutil.rmtree(folder)
