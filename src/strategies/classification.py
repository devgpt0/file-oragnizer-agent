from __future__ import annotations

from pathlib import Path

CATEGORY_EXTENSIONS: dict[str, set[str]] = {
    "Images": {
        ".jpeg",
        ".jpg",
        ".png",
        ".gif",
        ".bmp",
        ".webp",
        ".tiff",
        ".svg",
        ".heic",
    },
    "Documents": {
        ".pdf",
        ".txt",
        ".md",
        ".ppt",
        ".pptx",
        ".doc",
        ".docx",
        ".xls",
        ".xlsx",
        ".csv",
        ".rtf",
        ".odt",
    },
    "Videos": {".mp4", ".mkv", ".mov", ".avi", ".wmv", ".flv", ".webm", ".m4v"},
    "Programs": {
        ".exe",
        ".msi",
        ".msix",
        ".zip",
        ".rar",
        ".7z",
        ".tar",
        ".gz",
        ".iso",
    },
    "Code": {
        ".java",
        ".py",
        ".js",
        ".ts",
        ".jsx",
        ".tsx",
        ".html",
        ".css",
        ".json",
        ".xml",
        ".yaml",
        ".yml",
        ".c",
        ".cpp",
        ".cs",
        ".go",
        ".rs",
        ".php",
        ".ipynb",
        ".sh",
        ".sql",
    },
}

EXTENSION_TO_CATEGORY: dict[str, str] = {
    extension: category
    for category, extensions in CATEGORY_EXTENSIONS.items()
    for extension in extensions
}

MANAGED_FOLDERS: set[str] = set(CATEGORY_EXTENSIONS)


def normalize_extension(path: Path) -> str:
    """Return the normalized lowercase extension for a file path."""

    return path.suffix.lower()


def classify_file(path: Path) -> str | None:
    """Return the destination category for a file or None if unsupported."""

    return EXTENSION_TO_CATEGORY.get(normalize_extension(path))
