import time
import shutil
import threading
import logging
from pathlib import Path
from logging.handlers import RotatingFileHandler

from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

from smartfs.organizer import classify_file, get_unique_path


logger = logging.getLogger("smartfs")


def setup_logging():
    log_directory = Path.home() / ".local" / "state" / "smartfs"
    log_directory.mkdir(parents=True, exist_ok=True)

    if not logger.handlers:
        logger.setLevel(logging.INFO)

        handler = RotatingFileHandler(
            log_directory / "smartfs.log",
            maxBytes=1_000_000,
            backupCount=3
        )

        formatter = logging.Formatter(
            "%(asctime)s | %(levelname)s | %(message)s"
        )

        handler.setFormatter(formatter)
        logger.addHandler(handler)


class FileHandler(FileSystemEventHandler):

    def __init__(self, directory):
        self.directory = Path(directory).resolve()
        self.processing = set()
        self.lock = threading.Lock()

    def on_created(self, event):
        if event.is_directory:
            return

        self.process_file(Path(event.src_path))

    def on_moved(self, event):
        if event.is_directory:
            return

        self.process_file(Path(event.dest_path))

    def process_file(self, file_path):
        temporary_extensions = (".crdownload", ".part", ".tmp")

        if file_path.parent.resolve() != self.directory:
            return

        if file_path.name.startswith("."):
            return

        if file_path.name.lower().endswith(temporary_extensions):
            return

        file_key = str(file_path.resolve())

        with self.lock:
            if file_key in self.processing:
                return

            self.processing.add(file_key)

        threading.Thread(
            target=self.process_safely,
            args=(file_path, file_key),
            daemon=True
        ).start()

    def process_safely(self, file_path, file_key):
        try:
            self.organize_file(file_path)
        except Exception:
            logger.exception("Failed to organize: %s", file_path.name)
        finally:
            with self.lock:
                self.processing.discard(file_key)

    def organize_file(self, file_path):
        if file_path.is_symlink() or not file_path.is_file():
            return

        previous_size = -1
        stable_checks = 0

        for _ in range(30):
            try:
                current_size = file_path.stat().st_size
            except FileNotFoundError:
                return

            if current_size == previous_size:
                stable_checks += 1
            else:
                stable_checks = 0

            if stable_checks >= 3:
                break

            previous_size = current_size
            time.sleep(1)
        else:
            logger.warning("File still changing; skipped: %s", file_path.name)
            return

        if not file_path.exists():
            return

        category = classify_file(file_path)
        category_folder = self.directory / category
        destination = get_unique_path(category_folder / file_path.name)

        category_folder.mkdir(exist_ok=True)

        try:
            shutil.move(str(file_path), str(destination))

            message = f"Moved {file_path.name} -> {category}/"
            print(message)
            logger.info(message)

        except FileNotFoundError:
            logger.warning("File disappeared before moving: %s", file_path.name)

    def on_error(self, event):
        logger.error("Filesystem error: %s", event)


def watch_directory(directory):
    directory = Path(directory).expanduser().resolve()

    if not directory.is_dir():
        raise ValueError("Invalid directory")

    setup_logging()

    event_handler = FileHandler(directory)
    observer = Observer()

    observer.schedule(event_handler, str(directory), recursive=False)
    observer.start()

    print(f"SmartFS is monitoring: {directory}")
    print("Press Ctrl+C to stop.")

    logger.info("Started monitoring: %s", directory)

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nStopping SmartFS...")
        logger.info("Stopped monitoring: %s", directory)
        observer.stop()
    finally:
        observer.join()
