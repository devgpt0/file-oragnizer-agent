# File Organizer Agent Implementation

This project builds a Python agent that watches the Downloads folder and organizes files automatically.

## Target Folder

```text
C:\Users\RamanujSahu\Downloads
```

## Functional Requirements

- Watch the Downloads folder for newly created or moved files
- Organize existing files already present in the folder
- Detect file type using file extension
- Rename files by appending date and time
- Move files into category folders

## Supported Categories

- `Images`
  Extensions: `.jpeg`, `.jpg`, `.png`, `.gif`, `.bmp`, `.webp`, `.tiff`, `.svg`, `.heic`
- `Documents`
  Extensions: `.pdf`, `.txt`, `.md`, `.ppt`, `.pptx`, `.doc`, `.docx`, `.xls`, `.xlsx`, `.csv`, `.rtf`, `.odt`
- `Videos`
  Extensions: `.mp4`, `.mkv`, `.mov`, `.avi`, `.wmv`, `.flv`, `.webm`, `.m4v`
- `Programs`
  Extensions: `.exe`, `.msi`, `.msix`, `.zip`, `.rar`, `.7z`, `.tar`, `.gz`, `.iso`
- `Code`
  Extensions: `.java`, `.py`, `.js`, `.ts`, `.jsx`, `.tsx`, `.html`, `.css`, `.json`, `.xml`, `.yaml`, `.yml`, `.c`, `.cpp`, `.cs`, `.go`, `.rs`, `.php`, `.ipynb`, `.sh`, `.sql`

## Technical Requirements

- Language: Python
- Package manager: `uv`
- Watcher package: `watchdog`
- Test framework: `pytest`
- Linter: `ruff`

## Scalable Source Structure

```text
src/
|-- agent/
|   |-- cli.py
|   `-- download_agent.py
|-- core/
|   |-- models.py
|   `-- settings.py
|-- strategies/
|   |-- classification.py
|   `-- naming.py
|-- task/
|   `-- organize_task.py
`-- workflow/
    `-- download_workflow.py
```

## Layer Responsibilities

- `agent`
  High-level entry point used by the CLI
- `core`
  Shared settings and result models
- `strategies`
  File classification and naming behavior
- `task`
  File organization logic such as scan, rename, move, and file-ready checks
- `workflow`
  `watchdog` observer and event handling

## Flow Diagram

```text
Downloads folder
    |
Initial scan + watchdog observer
    |
Workflow receives file event
    |
Task waits for file stability
    |
Strategy classifies extension and builds timestamped name
    |
File moves to its category folder
```

## Quality Requirements

- Legacy flat modules removed
- Pytest coverage for classification, task behavior, and workflow events
- Ruff configuration added for import sorting and basic lint checks
