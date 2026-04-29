from __future__ import annotations

from core.settings import OrganizerSettings
from task.organize_task import FileOrganizationTask
from workflow.download_workflow import DownloadWorkflow


class FileOrganizerAgent:
    """High-level service used by the CLI."""

    def __init__(self, settings: OrganizerSettings) -> None:
        self.settings = settings
        self.task = FileOrganizationTask(settings)
        self.workflow = DownloadWorkflow(settings, self.task)

    def run_scan(self) -> None:
        self.task.scan_existing_files()

    def start_watch(self) -> None:
        self.task.scan_existing_files()
        self.workflow.start()

    def stop_watch(self) -> None:
        self.workflow.stop()
