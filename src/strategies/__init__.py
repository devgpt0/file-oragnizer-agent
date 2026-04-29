"""Classification and naming strategies."""

from .classification import (
    CATEGORY_EXTENSIONS,
    MANAGED_FOLDERS,
    classify_file,
    normalize_extension,
)
from .naming import TIMESTAMP_PATTERN, build_available_path, build_timestamped_path

__all__ = [
    "CATEGORY_EXTENSIONS",
    "MANAGED_FOLDERS",
    "TIMESTAMP_PATTERN",
    "build_available_path",
    "build_timestamped_path",
    "classify_file",
    "normalize_extension",
]
