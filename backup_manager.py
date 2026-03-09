import sys
import shutil
from pathlib import Path
from datetime import datetime


def log(message):
    with open("backup_log.txt", "a") as f:
        f.write(f"{datetime.now()} | {message}\n")


def backup_files(source_dir, backup_dir):

    source = Path(source_dir)
    backup = Path(backup_dir)

    backup.mkdir(exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    for file in source.glob("*"):

        if file.suffix not in [".csv", ".json"]:
            continue

        new_name = f"{file.stem}_{timestamp}{file.suffix}"
        destination = backup / new_name

        shutil.copy2(file, destination)

        log(f"COPIED | {destination.name}")

        maintain_backups(file, backup)


def maintain_backups(original_file, backup_dir):

    pattern = f"{original_file.stem}_*{original_file.suffix}"

    backups = sorted(backup_dir.glob(pattern))

    if len(backups) > 5:

        old_backups = backups[:-5]

        for old in old_backups:
            old.unlink()
            log(f"DELETED | {old.name}")


def main():

    if len(sys.argv) != 3:
        print("Usage: python backup_manager.py <source_directory> <backup_directory>")
        sys.exit(1)

    source_directory = sys.argv[1]
    backup_directory = sys.argv[2]

    backup_files(source_directory, backup_directory)


if __name__ == "__main__":
    main()