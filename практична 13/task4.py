
import random
import math
from datetime import datetime
from pathlib import Path

NAME = "Oksana Makarchyk, I-23"
YEAR = 2008

random.seed(YEAR)


def create_questions():
    root = random.randint(5, 20)
    factorial_number = random.randint(3, 6)

    a = random.randint(20, 80)
    b = random.randint(10, 60)

    n = random.randint(5, 10)
    k = random.randint(2, n - 1)

    percent = random.choice([5, 10, 15, 20, 25])
    amount = random.randint(10, 50) * 20

    return [
        (f"sqrt({root ** 2})", math.isqrt(root ** 2)),
        (f"{factorial_number}!", math.factorial(factorial_number)),
        (f"gcd({a}, {b})", math.gcd(a, b)),
        (f"comb({n}, {k})", math.comb(n, k)),
        (
            f"{percent}% of {amount}",
            percent * amount // 100
        )
    ]


def main():
    print(NAME)

    questions = create_questions()

    start = datetime.now()
    score = 0

    for number, (question, answer) in enumerate(questions, start=1):
        user_answer = input(f"{number}) {question} = ")

        try:
            if int(user_answer) == answer:
                print("   correct")
                score += 1
            else:
                print(f"   wrong, answer: {answer}")
        except ValueError:
            print(f"   wrong, answer: {answer}")

    end = datetime.now()
    seconds = (end - start).total_seconds()

    print(f"score: {score}/5, time: {seconds:.1f} s")

    results = Path(__file__).parent / "results"
    results.mkdir(exist_ok=True)

    history = results / "history.csv"

    if not history.exists():
        history.write_text(
            "# datetime;score;seconds\n",
            encoding="utf-8"
        )

    attempt_time = end.strftime("%Y-%m-%d %H:%M")

    with history.open("a", encoding="utf-8") as file:
        file.write(f"{attempt_time};{score};{seconds:.1f}\n")

    attempts = []

    for line in history.read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#"):
            continue

        try:
            time_text, points, duration = line.split(";")
            attempts.append(
                (int(points), float(duration), time_text)
            )
        except ValueError:
            continue

    best = max(attempts, key=lambda item: (item[0], -item[1]))

    print(f"attempts: {len(attempts)}")
    print(
        f"best: {best[0]}/5 in {best[1]:.1f} s "
        f"({best[2]})"
    )


if __name__ == "__main__":
    main()
