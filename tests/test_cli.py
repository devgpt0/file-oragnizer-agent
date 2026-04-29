from __future__ import annotations

from pathlib import Path

from agent.cli import build_parser
from core.settings import DEFAULT_WATCH_DIRECTORY


def test_build_parser_defaults_to_default_watch_directory() -> None:
    args = build_parser().parse_args([])

    assert args.directory == DEFAULT_WATCH_DIRECTORY


def test_build_parser_accepts_custom_directory(tmp_path: Path) -> None:
    args = build_parser().parse_args([str(tmp_path)])

    assert args.directory == tmp_path
