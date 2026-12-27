import json
import shutil
from pathlib import Path

CONFIG_FILE = Path(__file__).parent.parent / "config.json"


def load_categories():
    with open(CONFIG_FILE, "r") as file:
        return json.load(file)


def classify_file(file_path):
    extension = Path(file_path).suffix.lower()
    categories = load_categories()

    for category, extensions in categories.items():
        if extension in extensions:
            return category

    return "Others"


def get_unique_path(destination):
    destination = Path(destination)

    if not destination.exists():
        return destination

    counter = 1

    while True:
        new_name = destination.with_name(
            f"{destination.stem}_{counter}{destination.suffix}"
        )

        if not new_name.exists():
            return new_name

        counter += 1


def organize_directory(directory, dry_run=False):
    directory = Path(directory).expanduser().resolve()

    if not directory.is_dir():
        raise ValueError("Invalid directory")

    moved = 0

    for file_path in directory.iterdir():

        if not file_path.is_file() or file_path.is_symlink():
            continue

        category = classify_file(file_path)
        category_folder = directory / category
        destination = get_unique_path(category_folder / file_path.name)

        if dry_run:
            print(f"Would move: {file_path.name} -> {category}/")
        else:
            category_folder.mkdir(exist_ok=True)
            shutil.move(str(file_path), str(destination))
            print(f"Moved: {file_path.name} -> {category}/")

        moved += 1

    if dry_run:
        print(f"\nDry run completed! {moved} files would be moved.")
    else:
        print(f"\nOrganization completed! {moved} files moved.")
