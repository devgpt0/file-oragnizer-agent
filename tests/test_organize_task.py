from __future__ import annotations

from pathlib import Path

import pytest

from core.settings import OrganizerSettings
from task.organize_task import FileOrganizationTask


def build_task(tmp_path: Path) -> FileOrganizationTask:
    settings = OrganizerSettings(
        watch_directory=tmp_path,
        stability_checks=1,
        stability_delay_seconds=0.01,
        settle_timeout_seconds=0.05,
    )
    return FileOrganizationTask(settings)


def test_organize_file_moves_image_into_category_folder(tmp_path: Path) -> None:
    task = build_task(tmp_path)
    source = tmp_path / "photo.jpg"
    source.write_text("image")

    result = task.organize_file(source)

    assert result.category == "Images"
    assert result.destination is not None
    assert result.destination.parent == tmp_path / "Images"
    assert result.destination.exists()
    assert "_20" in result.destination.stem


def test_organize_file_moves_spreadsheet_into_documents(tmp_path: Path) -> None:
    task = build_task(tmp_path)
    source = tmp_path / "budget.xlsx"
    source.write_text("spreadsheet")

    result = task.organize_file(source)

    assert result.category == "Documents"
    assert result.destination is not None
    assert result.destination.parent == tmp_path / "Documents"


def test_organize_file_skips_unknown_extensions(tmp_path: Path) -> None:
    task = build_task(tmp_path)
    source = tmp_path / "data.bin"
    source.write_text("raw")

    result = task.organize_file(source)

    assert result.category is None
    assert result.destination is None
    assert source.exists()


def test_scan_existing_files_organizes_only_files(tmp_path: Path) -> None:
    task = build_task(tmp_path)
    (tmp_path / "notes.txt").write_text("hello")
    (tmp_path / "script.py").write_text("print('hi')")
    (tmp_path / "nested").mkdir()

    results = task.scan_existing_files()

    assert len(results) == 2
    assert (tmp_path / "Documents").exists()
    assert (tmp_path / "Code").exists()


def test_wait_until_ready_returns_false_for_missing_file(tmp_path: Path) -> None:
    task = build_task(tmp_path)

    assert task.wait_until_ready(tmp_path / "missing.pdf") is False


def test_rename_conflict_generates_unique_name(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    task = build_task(tmp_path)
    first = tmp_path / "report.txt"
    first.write_text("a")

    class FrozenDateTime:
        @classmethod
        def now(cls):  # noqa: ANN206
            from datetime import datetime

            return datetime(2026, 4, 28, 18, 0, 0)

    monkeypatch.setattr("strategies.naming.datetime", FrozenDateTime)

    result_one = task.organize_file(first)
    recreated = tmp_path / "report.txt"
    recreated.write_text("c")
    result_two = task.organize_file(recreated)

    assert result_one.destination is not None
    assert result_two.destination is not None
    assert result_one.destination.name != result_two.destination.name
