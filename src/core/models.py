from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path


@dataclass(slots=True)
class OrganizationResult:
    source: Path
    destination: Path | None
    category: str | None
    renamed: bool
    moved: bool
