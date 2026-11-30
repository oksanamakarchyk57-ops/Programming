
import sys
from pathlib import Path
from datetime import date
from collections import defaultdict

FILE = Path("data/expenses.csv")


def read_file():
    """Перевіряє файл і читає його."""
    try:
        if not FILE.exists():
            raise FileNotFoundError

        if FILE.is_dir():
            raise IsADirectoryError

        return FILE.read_text(encoding="utf-8").splitlines()

    except FileNotFoundError:
        print("error: file not found", file=sys.stderr)
    except IsADirectoryError:
        print("error: path is a directory", file=sys.stderr)
    except UnicodeDecodeError:
        print("error: file is not UTF-8", file=sys.stderr)
    except OSError as error:
        print(f"error: {error}", file=sys.stderr)

    sys.exit(1)


def parse_row(line):
    """Перевіряє один рядок витрат."""
    parts = line.split(";")

    if len(parts) != 4:
        raise ValueError("wrong number of fields")

    day, category, amount, note = parts

    date.fromisoformat(day)

    if not category.strip():
        raise ValueError("empty category")

    value = float(amount)

    if value < 0:
        raise ValueError("negative amount")

    return day, category, value, note


def get_expenses(lines):
    expenses = []
    skipped = []

    for number, line in enumerate(lines[1:], start=2):
        if not line.strip() or line.startswith("#"):
            continue

        try:
            expenses.append(parse_row(line))
        except ValueError as error:
            skipped.append(f"line {number}: {error}")

    return expenses, skipped


def show_skipped(skipped):
    if skipped:
        print("Skipped rows:", file=sys.stderr)
        for item in skipped:
            print(item, file=sys.stderr)


def add_expense(args):
    if len(args) < 4:
        print("usage: add <date> <category> <amount> <note>")
        return 2

    line = ";".join(args[:3] + [" ".join(args[3:])])

    try:
        parse_row(line)
    except ValueError as error:
        print(f"error: invalid expense: {error}")
        return 1

    lines = read_file()

    with FILE.open("a", encoding="utf-8") as file:
        file.write(line + "\n")

    print("Expense added")
    return 0


def list_expenses():
    lines = read_file()
    expenses, skipped = get_expenses(lines)

    for item in expenses:
        print(item)

    print("Total:", sum(item[2] for item in expenses))
    show_skipped(skipped)
    return 0


def report():
    lines = read_file()
    expenses, skipped = get_expenses(lines)

    if not expenses:
        print("Nothing to report")
        show_skipped(skipped)
        return 1

    categories = defaultdict(float)

    for day, category, amount, note in expenses:
        categories[category] += amount

    total = sum(item[2] for item in expenses)

    result = ["EXPENSES REPORT", ""]

    for category, amount in sorted(
        categories.items(), key=lambda item: item[1], reverse=True
    ):
        result.append(f"{category}: {amount:.2f}")

    result.append(f"\nTotal: {total:.2f}")

    report_text = "\n".join(result)
    print(report_text)

    Path("reports").mkdir(exist_ok=True)
    Path("reports/expenses_report.txt").write_text(
        report_text, encoding="utf-8"
    )

    show_skipped(skipped)
    return 0


def main():
    if len(sys.argv) < 2:
        print("usage: python task3.py <add|list|report>")
        return 2

    command = sys.argv[1]

    if command == "add":
        return add_expense(sys.argv[2:])
    elif command == "list" and len(sys.argv) == 2:
        return list_expenses()
    elif command == "report" and len(sys.argv) == 2:
        return report()
    else:
        print("usage: python task3.py <add|list|report>")
        return 2


if __name__ == "__main__":
    sys.exit(main())
