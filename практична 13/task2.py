
import math
import sys
from pathlib import Path
from datetime import date, timedelta
from collections import defaultdict

NAME = "Oksana Makarchyk, I-23"
FILE = Path(__file__).parent / "data" / "expenses.csv"


def read_expenses():
    expenses = []

    try:
        if not FILE.exists():
            raise FileNotFoundError

        if FILE.is_dir():
            raise IsADirectoryError

        lines = FILE.read_text(encoding="utf-8").splitlines()

    except FileNotFoundError:
        print("error: file not found", file=sys.stderr)
        sys.exit(1)
    except IsADirectoryError:
        print("error: path is a directory", file=sys.stderr)
        sys.exit(1)
    except UnicodeDecodeError:
        print("error: file is not UTF-8", file=sys.stderr)
        sys.exit(1)
    except OSError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)

    for number, line in enumerate(lines[1:], start=2):
        if not line.strip() or line.startswith("#"):
            continue

        try:
            parts = line.split(";")

            if len(parts) != 4:
                raise ValueError("wrong number of fields")

            day = date.fromisoformat(parts[0])
            amount = float(parts[2])

            if amount < 0:
                raise ValueError("negative amount")

            expenses.append((day, amount))

        except ValueError as error:
            print(
                f"warning: line {number}: {error}",
                file=sys.stderr
            )

    return expenses


def main():
    print(NAME)

    expenses = read_expenses()

    if not expenses:
        print("No valid expenses")
        return

    expenses.sort(key=lambda item: item[0])

    first_day = expenses[0][0]
    last_day = expenses[-1][0]

    days_count = (last_day - first_day).days + 1

    print(
        f"period: {first_day:%d.%m.%Y} ({first_day:%A}) - "
        f"{last_day:%d.%m.%Y} ({last_day:%A}), "
        f"{days_count} days"
    )

    daily = defaultdict(list)

    for day, amount in expenses:
        daily[day].append(amount)

    weekday_totals = [0.0] * 7

    for day, amounts in daily.items():
        weekday_totals[day.weekday()] += math.fsum(amounts)

    print("\nweekday      total")

    for i, total in enumerate(weekday_totals):
        weekday = date(2026, 1, 5 + i).strftime("%A")
        print(f"{weekday:<12} {total:>8.2f}")

    all_days = []
    current = first_day

    while current <= last_day:
        all_days.append(math.fsum(daily[current]))
        current += timedelta(days=1)

    total = math.fsum(all_days)
    average = total / days_count

    variance = math.fsum(
        (amount - average) ** 2 for amount in all_days
    ) / days_count

    deviation = math.sqrt(variance)

    top_day = max(daily, key=lambda day: math.fsum(daily[day]))
    top_amount = math.fsum(daily[top_day])

    no_spend = sum(1 for amount in all_days if amount == 0)

    month_start = last_day.replace(day=1)

    if last_day.month == 12:
        next_month = date(last_day.year + 1, 1, 1)
    else:
        next_month = date(last_day.year, last_day.month + 1, 1)

    days_in_month = (next_month - month_start).days
    days_left = days_in_month - last_day.day
    forecast = average * days_in_month

    print(f"\ntotal:         {total:.2f}")
    print(f"per day:       {average:.2f} +- {deviation:.2f}")
    print(
        f"top day:       {top_day:%d.%m.%Y} "
        f"({top_day:%A}), {top_amount:.2f}"
    )
    print(f"no-spend days: {no_spend}")

    print(
        f"days in {last_day:%B}: {days_in_month}, "
        f"left after {last_day:%d.%m}: {days_left}"
    )
    print(f"month forecast: {forecast:.2f}")


if __name__ == "__main__":
    main()
