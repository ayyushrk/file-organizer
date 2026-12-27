# SmartFS – Cross-Platform File Organizer

SmartFS is a Python-based file organization utility that automatically classifies files into category-based folders and monitors directories to organize newly added files in real time.

## Features

- **Automatic File Classification** – Classifies files based on their extensions.
- **Real-Time Monitoring** – Detects and organizes newly added files using Watchdog.
- **Custom Categories** – Supports configurable file categories through `config.json`.
- **Duplicate Handling** – Prevents overwriting by generating unique filenames.
- **Dry-Run Mode** – Previews file movements without modifying files.
- **Download Protection** – Ignores hidden files and incomplete downloads.
- **File Stability Check** – Waits for files to finish writing before moving them.
- **Logging** – Records file movements and errors with rotating log files.
- **Automated Testing** – Includes tests using Pytest.

## Supported File Categories

| Category | File Extensions |
|---|---|
| Images | JPG, JPEG, PNG, GIF, SVG, WEBP |
| Documents | PDF, DOC, DOCX, TXT, ODT |
| Videos | MP4, MKV, AVI, MOV |
| Audio | MP3, WAV, FLAC, AAC |
| Archives | ZIP, TAR, GZ, RAR, 7Z |
| Code | PY, JAVA, C, CPP, JS, HTML, CSS |
| Fonts | TTF, OTF |
| Others | Unrecognized extensions |

## Technologies Used

- Python
- Watchdog
- pathlib and shutil
- Pytest

## Installation

Clone the repository:

```bash
git clone https://github.com/ayyushrk/smartfs.git
cd smartfs
```

Create a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements-dev.txt
```

## Usage

### 1. Organize a Directory

```bash
python -m smartfs.cli organize ~/Downloads
```

Organizes existing files into category-based folders.

### 2. Preview File Movements

```bash
python -m smartfs.cli organize ~/Downloads --dry-run
```

Previews the organization process without moving files.

### 3. Classify a File

```bash
python -m smartfs.cli classify ~/Downloads/example.pdf
```

Displays the category of a specified file.

### 4. Monitor a Directory

```bash
python -m smartfs.cli watch ~/Downloads
```

Automatically organizes newly added files in real time.

Press `Ctrl+C` to stop monitoring.

**Note:** Watch mode processes new filesystem events after monitoring starts. It does not automatically organize files already present in the directory.

## Configuration

File categories and their extensions can be customized using `config.json`.

Unrecognized extensions are automatically assigned to the `Others` category.

## Logging

SmartFS maintains logs of file movements and errors.

Default log location on Linux:

```text
~/.local/state/smartfs/smartfs.log
```

Log rotation is implemented to limit disk usage.

## Running Tests

Execute the automated test suite:

```bash
python -m pytest -v
```

## Project Structure

```text
smartfs/
├── smartfs/
│   ├── __init__.py
│   ├── cli.py
│   ├── organizer.py
│   └── watcher.py
├── tests/
│   ├── test_organizer.py
│   └── test_watcher.py
├── config.json
├── requirements.txt
├── requirements-dev.txt
└── README.md
```

## Platform Compatibility

The project uses Python libraries that support Linux, Windows, and macOS. Development and testing have currently been performed on Linux; other platforms have not yet been verified.

## License

This project is licensed under the [MIT License](LICENSE).

You are free to use, modify, and distribute this software under the terms of the license.
