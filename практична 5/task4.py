
def read_grade(prompt):
    """Read a valid grade from 0 to 100."""
    while True:
        try:
            grade = int(input(prompt))
            if 0 <= grade <= 100:
                return grade
            print("Grade must be from 0 to 100")
        except ValueError:
            print("Enter a whole number")


def to_letter(grade):
    """Convert a score into a letter grade."""
    if grade >= 90:
        return "A"
    if grade >= 82:
        return "B"
    if grade >= 74:
        return "C"
    if grade >= 64:
        return "D"
    if grade >= 60:
        return "E"
    return "F"


def average(grades):
    """Calculate the average grade."""
    return sum(grades) / len(grades)


def count_above(grades, limit):
    """Count grades above the given limit."""
    count = 0
    for grade in grades:
        if grade > limit:
            count += 1
    return count


def print_report(name, group, grades):
    """Print the report with grades and statistics."""
    avg = average(grades)

    print("\nStudent:", name)
    print("Group:", group)
    print("Grades:", grades)
    print("Average:", f"{avg:.2f}")
    print("Letter grade:", to_letter(avg))
    print("Best grade:", max(grades))
    print("Worst grade:", min(grades))
    print("Above average:", count_above(grades, avg))


def main():
    """Run the grade report program."""
    name = "Oksana"
    group = "I-23"

    n = max(3, len(name))
    grades = []

    print(name, group)
    print("Enter", n, "grades:")

    for i in range(n):
        grade = read_grade("Enter grade: ")
        grades.append(grade)

    print_report(name, group, grades)


main()
