
import sys
import math
import shutil
from pathlib import Path
from datetime import datetime


def format_size(size):
    """Перетворює розмір файлу у зручний формат."""
    units = ["B", "KB", "MB", "GB"]

    if size == 0:
        return "0 B"

    index = min(int(math.log(size, 1024)), 3)
    value = size / (1024 ** index)

    return f"{value:.1f} {units[index]}"


def main():
    args = sys.argv[1:]
    dry_run = False

    if args and args[0] == "--dry-run":
        dry_run = True
        args = args[1:]

    if len(args) != 1:
        print("usage: python task3.py [--dry-run] <dir>")
        return 2

    directory = Path(args[0])

    if not directory.exists() or not directory.is_dir():
        print(f"error: {directory} is not a directory")
        return 1

    files = []

    for file in directory.iterdir():
        if file.is_file():
            modified = datetime.fromtimestamp(file.stat().st_mtime)
            files.append((file, modified))

    if not files:
        print("No files found")
        return 0

    files.sort(key=lambda item: item[1])

    print("Oksana Makarchyk, I-23")

    plan = []
    folders = set()

    for file, modified in files:
        folder_name = modified.strftime("%Y-%m")
        destination = directory / folder_name / file.name

        size = format_size(file.stat().st_size)

        print(
            f"{file.name:<20} {size:>10}  "
            f"{modified:%d.%m.%Y %H:%M}  -> {folder_name}/"
        )

        plan.append((file, destination))
        folders.add(folder_name)

    for source, destination in plan:
        if destination.exists():
            print(
                f"error: {destination} already exists, "
                "nothing was moved"
            )
            return 1

    if dry_run:
        print(
            f"{len(files)} files, {len(folders)} folders "
            "(dry run, nothing moved)"
        )
        return 0

    try:
        for source, destination in plan:
            destination.parent.mkdir(exist_ok=True)
            shutil.move(str(source), str(destination))

    except OSError as error:
        print(f"error: {error}")
        return 1

    print(f"{len(files)} files, {len(folders)} folders")

    reports = Path(__file__).parent / "reports"
    reports.mkdir(exist_ok=True)

    now = datetime.now()
    report_name = now.strftime("organize_%Y%m%d_%H%M.txt")
    report_path = reports / report_name

    report_text = "\n".join(
        f"{source.name} -> {destination.parent.name}/"
        for source, destination in plan
    )

    report_path.write_text(report_text, encoding="utf-8")

    print(f"report saved to: {report_path}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
