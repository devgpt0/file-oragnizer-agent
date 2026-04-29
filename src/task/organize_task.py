from __future__ import annotations

import time
from pathlib import Path

from core.models import OrganizationResult
from core.settings import OrganizerSettings
from strategies.classification import MANAGED_FOLDERS, classify_file
from strategies.naming import build_available_path, build_timestamped_path


class FileOrganizationTask:
    """Task responsible for organizing files in the target directory."""

    def __init__(self, settings: OrganizerSettings) -> None:
        self.settings = settings

    def scan_existing_files(self) -> list[OrganizationResult]:
        """Organize supported files that already exist in the watch directory."""

        results: list[OrganizationResult] = []
        for path in self.settings.watch_directory.iterdir():
            if path.is_file():
                results.append(self.organize_file(path))
        return results

    def organize_file(self, file_path: Path) -> OrganizationResult:
        """Rename and move a file into its destination category folder."""

        file_path = Path(file_path)
        if not file_path.exists() or not file_path.is_file():
            return OrganizationResult(
                source=file_path,
                destination=None,
                category=None,
                renamed=False,
                moved=False,
            )

        if file_path.parent.name in MANAGED_FOLDERS:
            return OrganizationResult(
                source=file_path,
                destination=file_path,
                category=file_path.parent.name,
                renamed=False,
                moved=False,
            )

        category = classify_file(file_path)
        if category is None:
            return OrganizationResult(
                source=file_path,
                destination=None,
                category=None,
                renamed=False,
                moved=False,
            )

        renamed_path = self._rename_with_timestamp(file_path)
        destination_dir = self.settings.watch_directory / category
        destination_dir.mkdir(parents=True, exist_ok=True)
        destination_path = build_available_path(destination_dir / renamed_path.name)
        final_path = renamed_path.replace(destination_path)

        return OrganizationResult(
            source=file_path,
            destination=final_path,
            category=category,
            renamed=renamed_path != file_path,
            moved=True,
        )

    def wait_until_ready(self, file_path: Path) -> bool:
        """Wait until the file stops changing size long enough to be moved safely."""

        deadline = time.monotonic() + self.settings.settle_timeout_seconds
        last_size: int | None = None
        stable_rounds = 0

        while time.monotonic() < deadline:
            if not file_path.exists() or not file_path.is_file():
                time.sleep(self.settings.stability_delay_seconds)
                continue

            try:
                current_size = file_path.stat().st_size
            except OSError:
                time.sleep(self.settings.stability_delay_seconds)
                continue

            if current_size == last_size:
                stable_rounds += 1
                if stable_rounds >= self.settings.stability_checks:
                    return True
            else:
                stable_rounds = 0
                last_size = current_size

            time.sleep(self.settings.stability_delay_seconds)

        return False

    def _rename_with_timestamp(self, file_path: Path) -> Path:
        candidate = build_available_path(build_timestamped_path(file_path))
        if candidate == file_path:
            return file_path
        return file_path.replace(candidate)
