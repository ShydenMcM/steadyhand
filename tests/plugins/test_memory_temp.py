"""A unit run keeps its temporary folders in memory where the system has an in-memory filesystem
(#622): a report renamed over an existing one on a CI runner's disk once took more than the 1 s
unit limit."""

from pathlib import Path

import memory_temp

READ_AND_ENTER = 0o500


def _mounts(tmp_path: Path, *lines: str) -> Path:
    mounts = tmp_path / "mounts"
    mounts.write_text("".join(f"{line}\n" for line in lines), encoding="utf-8")
    return mounts


def test_a_unit_runs_temporary_folders_live_in_memory_where_the_system_has_memory(
    tmp_path: Path,
) -> None:
    memory = memory_temp.memory_folder()
    if memory is None:
        assert memory_temp.basetemp(memory) is None
    else:
        assert tmp_path.resolve().is_relative_to(memory.resolve())


def test_the_memory_folder_is_the_first_writable_in_memory_mount(tmp_path: Path) -> None:
    locked = tmp_path / "locked"
    locked.mkdir(mode=READ_AND_ENTER)
    shm = tmp_path / "shm"
    shm.mkdir()
    mounts = _mounts(
        tmp_path,
        f"/dev/sda1 {tmp_path} ext4 rw,relatime 0 0",
        f"tmpfs {locked} tmpfs rw,nosuid 0 0",
        f"tmpfs {shm} tmpfs rw,nosuid,nodev 0 0",
    )
    assert memory_temp.memory_folder(mounts) == shm


def test_a_system_with_only_disks_has_no_memory_folder(tmp_path: Path) -> None:
    mounts = _mounts(tmp_path, f"/dev/sda1 {tmp_path} ext4 rw,relatime 0 0")
    assert memory_temp.memory_folder(mounts) is None


def test_a_system_without_a_mount_table_has_no_memory_folder(tmp_path: Path) -> None:
    assert memory_temp.memory_folder(tmp_path / "absent") is None


def test_the_run_folder_is_made_inside_the_memory_folder(tmp_path: Path) -> None:
    folder = memory_temp.basetemp(tmp_path)
    assert folder is not None
    assert folder.parent == tmp_path
    assert folder.is_dir()


def test_without_a_memory_folder_pytest_keeps_its_own() -> None:
    assert memory_temp.basetemp(None) is None


def test_the_run_folder_is_removed_with_everything_in_it(tmp_path: Path) -> None:
    folder = tmp_path / "run"
    (folder / "a").mkdir(parents=True)
    (folder / "a" / "b.txt").write_text("x", encoding="utf-8")
    memory_temp.remove(folder)
    assert not folder.exists()
