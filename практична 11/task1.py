
import sys
from pathlib import Path

if len(sys.argv) < 2:
    print("usage: python task1.py <path> [<path> ...]")
    sys.exit(2)

checked = 0
failed = 0

for name in sys.argv[1:]:
    checked += 1
    path = Path(name)

    try:
        if path.is_dir():
            raise IsADirectoryError

        text = path.read_text(encoding="utf-8")

        if not text:
            raise ValueError("file is empty")

        lines = text.splitlines()
        print(f"ok: {name}: {len(lines)} lines, first: {lines[0]}")

    except FileNotFoundError:
        print(f"error: {name}: file not found (FileNotFoundError)")
        failed += 1
    except IsADirectoryError:
        print(f"error: {name}: is a directory (IsADirectoryError)")
        failed += 1
    except UnicodeDecodeError:
        print(f"error: {name}: not a UTF-8 text file (UnicodeDecodeError)")
        failed += 1
    except ValueError as error:
        print(f"error: {name}: {error}")
        failed += 1
    except PermissionError:
        print(f"error: {name}: permission denied (PermissionError)")
        failed += 1
    except OSError as error:
        print(f"error: {name}: {error} ({type(error).__name__})")
        failed += 1

print(f"checked {checked}, failed {failed}")
sys.exit(1 if failed else 0)
