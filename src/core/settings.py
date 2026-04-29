from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

DEFAULT_WATCH_DIRECTORY = Path(r"C:\Users\RamanujSahu\Downloads")


@dataclass(slots=True)
class OrganizerSettings:
    """Runtime settings for organizing files."""

    watch_directory: Path = DEFAULT_WATCH_DIRECTORY
    stability_checks: int = 3
    stability_delay_seconds: float = 0.5
    settle_timeout_seconds: float = 15.0

    def __post_init__(self) -> None:
        self.watch_directory = Path(self.watch_directory).expanduser().resolve()
