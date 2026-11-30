from collections import defaultdict


def parse_line(line):
    parts = line.strip().split(";")

    if len(parts) != 4:
        raise ValueError("Неправильна кількість полів")

    date, category, amount, comment = parts

    try:
        amount = float(amount)
    except ValueError:
        raise ValueError("Нечислова сума")

    return {
        "date": date,
        "category": category,
        "amount": amount,
        "comment": comment
    }


def total_by_category(records):
    totals = defaultdict(float)

    for record in records:
        totals[record["category"]] += record["amount"]

    return {
        category: round(total, 2)
        for category, total in totals.items()
    }


def load_expenses(path):
    records = []

    with open(path, "r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()

            if not line or line.startswith("#"):
                continue

            records.append(parse_line(line))

    return records