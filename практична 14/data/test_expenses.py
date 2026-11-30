import pytest

from expenses import parse_line, load_expenses, total_by_category


def test_parse_line_valid():
    record = parse_line("2026-09-21;food;85.50;lunch")
    assert record["category"] == "food"
    assert record["amount"] == 85.5


def test_parse_line_date():
    record = parse_line("2026-09-22;transport;25;bus")
    assert record["date"] == "2026-09-22"


def test_parse_line_comment():
    record = parse_line("2026-09-23;food;50;dinner")
    assert record["comment"] == "dinner"


def test_parse_line_bad_amount():
    with pytest.raises(ValueError):
        parse_line("2026-09-21;food;abc;lunch")


def test_parse_line_wrong_fields():
    with pytest.raises(ValueError):
        parse_line("2026-09-21;food;85.50")


@pytest.mark.parametrize(
    "line, category, amount",
    [
        ("2026-09-21;food;85.50;lunch", "food", 85.50),
        ("2026-09-22;transport;25;bus", "transport", 25.0),
        ("2026-09-23;food;50;dinner", "food", 50.0),
        ("2026-09-24;entertainment;120;cinema", "entertainment", 120.0),
        ("2026-09-25;coffee;45.50;drink", "coffee", 45.50),
    ]
)
def test_parse_line_parametrize(line, category, amount):
    record = parse_line(line)

    assert record["category"] == category
    assert record["amount"] == amount


def test_total_by_category(tmp_path):
    path = tmp_path / "expenses.csv"

    path.write_text(
        "# date;category;amount;comment\n"
        "2026-09-21;food;85.50;lunch\n"
        "\n"
        "2026-09-22;food;14.50;coffee\n",
        encoding="utf-8"
    )

    totals = total_by_category(load_expenses(path))
    assert totals == {"food": 100.0}


def test_real_expenses():
    records = load_expenses("data/expenses.csv")
    totals = total_by_category(records)

    print(totals)
    assert totals