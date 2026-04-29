from pathlib import Path

from watchdog.events import FileCreatedEvent, FileMovedEvent

from workflow.download_workflow import DownloadFolderEventHandler


class StubTask:
    def __init__(self) -> None:
        self.paths: list[Path] = []

    def wait_until_ready(self, path: Path) -> bool:
        return True

    def organize_file(self, path: Path) -> None:
        self.paths.append(path)


def test_created_event_triggers_organization(tmp_path: Path) -> None:
    handler = DownloadFolderEventHandler(StubTask())
    event = FileCreatedEvent(str(tmp_path / "sample.pdf"))

    handler.on_created(event)

    assert handler.task.paths == [tmp_path / "sample.pdf"]


def test_moved_event_uses_destination_path(tmp_path: Path) -> None:
    handler = DownloadFolderEventHandler(StubTask())
    event = FileMovedEvent(str(tmp_path / "sample.tmp"), str(tmp_path / "sample.pdf"))

    handler.on_moved(event)

    assert handler.task.paths == [tmp_path / "sample.pdf"]
