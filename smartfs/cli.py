import argparse
from pathlib import Path

from smartfs.organizer import organize_directory, classify_file
from smartfs.watcher import watch_directory


def main():
    parser = argparse.ArgumentParser(
        prog="smartfs",
        description="SmartFS - Linux File Organizer"
    )

    subparsers = parser.add_subparsers(dest="command", required=True)

    organize_parser = subparsers.add_parser(
        "organize",
        help="Organize files in a directory"
    )

    organize_parser.add_argument("directory")
    organize_parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Preview file movements without moving files"
    )

    classify_parser = subparsers.add_parser(
        "classify",
        help="Identify a file category"
    )

    classify_parser.add_argument("file")

    watch_parser = subparsers.add_parser(
        "watch",
        help="Automatically organize newly added files"
    )

    watch_parser.add_argument("directory")

    args = parser.parse_args()

    try:
        if args.command == "organize":
            organize_directory(args.directory, args.dry_run)

        elif args.command == "classify":
            file_path = Path(args.file).expanduser()

            if not file_path.is_file():
                parser.error("File does not exist")

            print(f"File: {file_path.name}")
            print(f"Category: {classify_file(file_path)}")

        elif args.command == "watch":
            watch_directory(args.directory)

    except (ValueError, OSError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
