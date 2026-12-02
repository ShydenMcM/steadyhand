"""PROBE for #622, never merged: times os.replace onto an existing file against onto a new name,
the way paths.replace_private writes a report (mkstemp, fchmod 0600, write, rename), on the runner's
/tmp. Usage: probe_622_rename.py <label> <rounds>"""

import os
import statistics
import sys
import tempfile
import time
from pathlib import Path

label, rounds = sys.argv[1], int(sys.argv[2])
TEXT = "x" * 6000 + "\n"  # about one backtest report's size
TEN_MS, HUNDRED_MS, ONE_S = 0.01, 0.1, 1.0


def write(folder: Path, name: str) -> float:
    descriptor, temporary = tempfile.mkstemp(dir=folder, prefix=f".{name}.")
    os.fchmod(descriptor, 0o600)
    with os.fdopen(descriptor, "w", encoding="utf-8") as file:
        file.write(TEXT)
    start = time.perf_counter()
    Path(temporary).replace(folder / name)
    return time.perf_counter() - start


def report(kind: str, times: list[float]) -> None:
    times.sort()
    print(
        f"{label} {kind}: n={len(times)} median={statistics.median(times) * 1e3:.3f}ms "
        f"p99={times[int(len(times) * 0.99)] * 1e3:.3f}ms max={times[-1] * 1e3:.1f}ms "
        f">10ms={sum(t > TEN_MS for t in times)} >100ms={sum(t > HUNDRED_MS for t in times)} "
        f">1s={sum(t > ONE_S for t in times)}",
        flush=True,
    )


over, fresh = [], []
with tempfile.TemporaryDirectory() as root:
    folder = Path(root)
    for index in range(rounds):
        over.append(write(folder, "report.md"))  # replaces the previous round's file
        fresh.append(write(folder, f"new-{index}.md"))  # nothing to replace
report("onto an existing file", over)
report("onto a new name", fresh)
