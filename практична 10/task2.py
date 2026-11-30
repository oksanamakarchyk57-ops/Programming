
from pathlib import Path
from datetime import datetime


def count_runs(path):
    if not path.exists():
        return 0

    with path.open("r", encoding="utf-8") as file:
        return sum(1 for line in file if line.strip())


def add_run(path, number):
    stamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with path.open("a", encoding="utf-8") as file:
        file.write(f"{number};{stamp};Oksana Makarchyk\n")


def show_history(path, last=3):
    with path.open("r", encoding="utf-8") as file:
        records = [line.strip() for line in file if line.strip()]

    print("runs so far:", len(records))
    print("last runs:")

    for record in records[-last:]:
        number, stamp, name = record.split(";")
        print(f"  # {number}  {stamp}  {name}")

    if records:
        first = records[0].split(";")
        print("first run was at", first[1])


def main():
    script_dir = Path(__file__).resolve().parent
    data_dir = script_dir / "data"
    data_dir.mkdir(exist_ok=True)

    path = data_dir / "runs.log"

    first_run = not path.exists()
    number = count_runs(path) + 1

    add_run(path, number)

    if first_run:
        print("History file has just been created!")

    print(f"Hello, Oksana Makarchyk! This is run number {number}.")

    show_history(path)


main()
