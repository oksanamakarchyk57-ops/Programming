
import sys
import shutil
from pathlib import Path

args = sys.argv[1:]

# Перевірка параметра --force
force = False

if args and args[0] == "--force":
    force = True
    args = args[1:]

# Перевірка кількості аргументів
if len(args) != 2:
    print("usage: python task2.py [--force] <source> <destination>")
    sys.exit(2)

source = Path(args[0])
destination = Path(args[1])

try:
    # Перевірка джерела
    if not source.exists():
        raise FileNotFoundError

    if source.is_dir():
        raise IsADirectoryError

    if not source.is_file():
        raise OSError("source is not a regular file")

    # Перевірка каталогу призначення
    if not destination.parent.exists():
        raise FileNotFoundError("destination folder not found")

    if not destination.parent.is_dir():
        raise NotADirectoryError("destination folder is not a directory")

    # Перевірка, чи призначення є каталогом
    if destination.exists() and destination.is_dir():
        raise IsADirectoryError("destination is a directory")

    # Перевірка однакових файлів
    if destination.exists() and source.samefile(destination):
        raise shutil.SameFileError(
            "source and destination are the same file"
        )

    # Перевірка існування файлу призначення
    if destination.exists() and not force:
        raise FileExistsError(
            "already exists, use --force to overwrite"
        )

    # Копіювання файлу
    shutil.copyfile(source, destination)

    print(f"copied: {source} -> {destination}")
    sys.exit(0)

except FileNotFoundError as error:
    if not source.exists():
        print(f"error: source {source} not found")
    else:
        print(f"error: {error}")

except IsADirectoryError:
    if source.is_dir():
        print(f"error: source {source} is a directory, not a file")
    else:
        print(f"error: destination {destination} is a directory, not a file")

except NotADirectoryError:
    print(f"error: destination folder {destination.parent} is not a directory")

except FileExistsError as error:
    print(f"error: {destination} {error}")

except shutil.SameFileError as error:
    print(f"error: {error}")

except PermissionError:
    print("error: permission denied")

except OSError as error:
    print(f"error: {error}")

sys.exit(1)
