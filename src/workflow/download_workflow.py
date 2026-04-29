from __future__ import annotations

from pathlib import Path

from watchdog.events import FileSystemEvent, FileSystemEventHandler
from watchdog.observers import Observer

from core.settings import OrganizerSettings
from task.organize_task import FileOrganizationTask


class DownloadFolderEventHandler(FileSystemEventHandler):
    """Trigger organization when files are created or moved into the watched folder."""

    def __init__(self, task: FileOrganizationTask) -> None:
        self.task = task

    def on_created(self, event: FileSystemEvent) -> None:
        if event.is_directory:
            return
        self._organize(Path(event.src_path))

    def on_moved(self, event: FileSystemEvent) -> None:
        if event.is_directory:
            return
        destination_path = getattr(event, "dest_path", None)
        if destination_path:
            self._organize(Path(destination_path))

    def _organize(self, path: Path) -> None:
        if self.task.wait_until_ready(path):
            self.task.organize_file(path)


class DownloadWorkflow:
    """Watch the configured directory and organize new files as they arrive."""

    def __init__(self, settings: OrganizerSettings, task: FileOrganizationTask) -> None:
        self.settings = settings
        self.task = task
        self.event_handler = DownloadFolderEventHandler(task)
        self.observer = Observer()

    def start(self) -> None:
        self.observer.schedule(
            self.event_handler,
            str(self.settings.watch_directory),
            recursive=False,
        )
        self.observer.start()

    def stop(self) -> None:
        self.observer.stop()
        if self.observer.is_alive():
            self.observer.join()
