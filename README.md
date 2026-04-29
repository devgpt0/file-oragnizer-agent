# File Organizer Agent

`file-organizer-agent` watches `C:\Users\RamanujSahu\Downloads`, waits for new files to finish downloading, renames them with a timestamp, and moves them into category folders based on extension.

The project uses:

- Python 3.11+
- `uv` for environment and package management
- `watchdog` for filesystem events
- `pytest` for tests
- `ruff` for linting

## Features

- Organizes both existing files and newly downloaded files
- Renames files with a `YYYYMMDD_HHMMSS` timestamp
- Uses a layered package structure for easier extension
- Ignores unsupported files
- Avoids name collisions by adding numeric suffixes when needed

## Default Watch Folder

```text
C:\Users\RamanujSahu\Downloads
```

## Supported Categories

| Folder | Extensions |
|---|---|
| `Images` | `.jpeg`, `.jpg`, `.png`, `.gif`, `.bmp`, `.webp`, `.tiff`, `.svg`, `.heic` |
| `Documents` | `.pdf`, `.txt`, `.md`, `.ppt`, `.pptx`, `.doc`, `.docx`, `.xls`, `.xlsx`, `.csv`, `.rtf`, `.odt` |
| `Videos` | `.mp4`, `.mkv`, `.mov`, `.avi`, `.wmv`, `.flv`, `.webm`, `.m4v` |
| `Programs` | `.exe`, `.msi`, `.msix`, `.zip`, `.rar`, `.7z`, `.tar`, `.gz`, `.iso` |
| `Code` | `.java`, `.py`, `.js`, `.ts`, `.jsx`, `.tsx`, `.html`, `.css`, `.json`, `.xml`, `.yaml`, `.yml`, `.c`, `.cpp`, `.cs`, `.go`, `.rs`, `.php`, `.ipynb`, `.sh`, `.sql` |

## Project Structure

```text
src/
|-- agent/
|   |-- __init__.py
|   |-- cli.py
|   `-- download_agent.py
|-- core/
|   |-- __init__.py
|   |-- models.py
|   `-- settings.py
|-- strategies/
|   |-- __init__.py
|   |-- classification.py
|   `-- naming.py
|-- task/
|   |-- __init__.py
|   `-- organize_task.py
`-- workflow/
    |-- __init__.py
    `-- download_workflow.py
```

## Architecture

- `core`
  Stores shared settings and result models.
- `strategies`
  Contains extension classification rules and naming rules.
- `task`
  Contains the file organization task that renames and moves files.
- `workflow`
  Integrates `watchdog` and triggers organization when files are created or moved.
- `agent`
  Exposes the high-level application service used by the CLI.

## Setup

Install `uv` on Windows if needed:

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

Install dependencies:

```bash
uv sync --extra dev
```

## Run Commands

Run a one-time scan of the default Downloads folder:

```bash
uv run file-organizer-agent scan
```

Start watching the default Downloads folder:

```bash
uv run file-organizer-agent watch
```

Override the watched directory manually:

```bash
uv run file-organizer-agent scan "C:\Users\RamanujSahu\Downloads"
uv run file-organizer-agent watch "C:\Users\RamanujSahu\Downloads"
```

## Testing And Linting

Run tests:

```bash
uv run pytest
```

Run a single test file:

```bash
uv run pytest tests/test_organize_task.py
```

Run Ruff:

```bash
uv run ruff check .
```

## How The Flow Works

1. The CLI builds the agent and target settings.
2. The agent runs an initial scan for existing files.
3. The workflow starts a `watchdog` observer.
4. When a file is created or moved into Downloads, the workflow waits for it to stabilize.
5. The organization task classifies, renames, and moves the file.

## Developer Notes

- The watcher is non-recursive and only watches the top level of Downloads.
- Managed category folders are skipped during future scans.
- Legacy flat modules were removed in favor of the layered package structure above.
- The project is ready for future additions like custom config files, logging, and new strategies.
