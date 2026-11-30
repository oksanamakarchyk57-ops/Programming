
from pathlib import Path
from datetime import datetime
import sys


NAME = "Oksana Makarchyk"
GROUP = "I-23"

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
REPORT_DIR = BASE_DIR / "reports"

EXPENSES_FILE = DATA_DIR / "expenses.csv"
REPORT_FILE = REPORT_DIR / "expenses_report.txt"

HEADER = "# date;category;amount;note"


def usage():
    print("usage: python task3.py add <date> <category> <amount> <note>")
    print("       python task3.py list")
    print("       python task3.py report")


def prepare_file():
    DATA_DIR.mkdir(exist_ok=True)
    REPORT_DIR.mkdir(exist_ok=True)

    if not EXPENSES_FILE.exists() or EXPENSES_FILE.stat().st_size == 0:
        EXPENSES_FILE.write_text(HEADER + "\n", encoding="utf-8")


def read_expenses():
    prepare_file()
    expenses = []

    with EXPENSES_FILE.open("r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()

            if not line or line.startswith("#"):
                continue

            parts = line.split(";", 3)

            if len(parts) != 4:
                continue

            date, category, amount, note = parts

            try:
                datetime.strptime(date, "%Y-%m-%d")
                amount = float(amount)
            except ValueError:
                continue

            expenses.append({
                "date": date,
                "category": category,
                "amount": amount,
                "note": note
            })

    return expenses


def add_expense(args):
    if len(args) < 4:
        print("error: add needs date, category, amount and note")
        usage()
        return

    date = args[0]
    category = args[1]
    amount_text = args[2]
    note = " ".join(args[3:])

    try:
        datetime.strptime(date, "%Y-%m-%d")
        amount = float(amount_text)

        if amount < 0:
            raise ValueError

    except ValueError:
        print("error: incorrect date or amount")
        return

    prepare_file()

    with EXPENSES_FILE.open("a", encoding="utf-8") as file:
        file.write(f"{date};{category};{amount:.2f};{note}\n")

    print(f"added: {date} {category} {amount:.2f} ({note})")


def list_expenses():
    expenses = read_expenses()

    print(f"{'date':<12}{'category':<14}{'amount':>9}  note")

    total = 0

    for item in expenses:
        print(
            f"{item['date']:<12}"
            f"{item['category']:<14}"
            f"{item['amount']:>9.2f}  "
            f"{item['note']}"
        )
        total += item["amount"]

    print(f"\n{len(expenses)} records, total {total:.2f}")


def make_report():
    expenses = read_expenses()

    if not expenses:
        print("No expenses to report.")
        return

    total = sum(item["amount"] for item in expenses)

    dates = [item["date"] for item in expenses]
    first_date = min(dates)
    last_date = max(dates)

    lines = []

    lines.append(f"Expenses report for {NAME} ({GROUP})")
    lines.append(f"Period: {first_date} .. {last_date}")
    lines.append(f"Records: {len(expenses)}")
    lines.append("")

    categories = {}

    for item in expenses:
        category = item["category"]

        if category not in categories:
            categories[category] = {
                "count": 0,
                "total": 0
            }

        categories[category]["count"] += 1
        categories[category]["total"] += item["amount"]

    lines.append(
        f"{'category':<12}{'count':>7}{'total':>11}"
        f"{'share':>9}  chart"
    )
    lines.append("-" * 55)

    sorted_categories = sorted(
        categories.items(),
        key=lambda item: item[1]["total"],
        reverse=True
    )

    for category, info in sorted_categories:
        share = info["total"] / total * 100
        chart = "#" * round(share / 5)

        lines.append(
            f"{category:<12}"
            f"{info['count']:>7}"
            f"{info['total']:>11.2f}"
            f"{share:>8.1f}%  {chart}"
        )

    lines.append("-" * 55)
    lines.append(f"{'total':<12}{len(expenses):>7}{total:>11.2f}{100:>8.1f}%")
    lines.append("")

    daily = {}

    for item in expenses:
        date = item["date"]
        daily[date] = daily.get(date, 0) + item["amount"]

    top_day = max(daily, key=daily.get)

    expensive = max(expenses, key=lambda item: item["amount"])

    
    start = datetime.strptime(first_date, "%Y-%m-%d")
    end = datetime.strptime(last_date, "%Y-%m-%d")
    days = (end - start).days + 1
    average = total / days

    lines.append(f"Top day: {top_day} ({daily[top_day]:.2f})")
    lines.append(
        f"Most expensive: {expensive['category']} "
        f"{expensive['amount']:.2f} ({expensive['note']})"
    )
    lines.append(f"Average per day: {average:.2f}")

    report = "\n".join(lines)

    REPORT_DIR.mkdir(exist_ok=True)
    REPORT_FILE.write_text(report + "\n", encoding="utf-8")

    print(report)
    print("\nreport saved to:", REPORT_FILE)



def main():
    if len(sys.argv) < 2:
        usage()
        return

    command = sys.argv[1]

    if command == "add":
        add_expense(sys.argv[2:])

    elif command == "list":
        list_expenses()

    elif command == "report":
        make_report()

    else:
        print("error: unknown command", command)
        usage()


main()
