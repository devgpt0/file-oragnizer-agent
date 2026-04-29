from __future__ import annotations

import re
from datetime import datetime
from pathlib import Path

TIMESTAMP_PATTERN = re.compile(r"_\d{8}_\d{6}$")


def build_timestamped_path(file_path: Path) -> Path:
    """Return a renamed path with a timestamp suffix and lowercase extension."""

    stem = file_path.stem
    if not TIMESTAMP_PATTERN.search(stem):
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        stem = f"{stem}_{timestamp}"

    return file_path.with_name(f"{stem}{file_path.suffix.lower()}")


def build_available_path(path: Path) -> Path:
    """Return a non-conflicting file path by adding a numeric suffix when needed."""

    if not path.exists():
        return path

    counter = 1
    while True:
        candidate = path.with_name(f"{path.stem}_{counter}{path.suffix}")
        if not candidate.exists():
            return candidate
        counter += 1
