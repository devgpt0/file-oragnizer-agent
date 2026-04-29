from __future__ import annotations

import argparse
import sys
import time
from pathlib import Path

from agent.download_agent import FileOrganizerAgent
from core.settings import DEFAULT_WATCH_DIRECTORY, OrganizerSettings


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="file-organizer-agent",
        description="Rename and organize files in a folder by extension.",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    scan_parser = subparsers.add_parser("scan", help="Organize existing files once.")
    scan_parser.add_argument(
        "directory",
        nargs="?",
        default=DEFAULT_WATCH_DIRECTORY,
        type=Path,
        help=f"Directory to scan. Defaults to {DEFAULT_WATCH_DIRECTORY}.",
    )

    watch_parser = subparsers.add_parser("watch", help="Watch a directory continuously.")
    watch_parser.add_argument(
        "directory",
        nargs="?",
        default=DEFAULT_WATCH_DIRECTORY,
        type=Path,
        help=f"Directory to watch. Defaults to {DEFAULT_WATCH_DIRECTORY}.",
    )

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    settings = OrganizerSettings(watch_directory=args.directory)
    if not settings.watch_directory.exists() or not settings.watch_directory.is_dir():
        parser.error(f"{settings.watch_directory} is not a valid directory.")

    organizer_agent = FileOrganizerAgent(settings)

    if args.command == "scan":
        organizer_agent.run_scan()
        return 0

    organizer_agent.start_watch()
    print(f"Watching {settings.watch_directory} for new files. Press Ctrl+C to stop.")

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        organizer_agent.stop_watch()
        print("Watcher stopped.")
        return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
