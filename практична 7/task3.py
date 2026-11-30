
def print_subjects(subjects):
    print("Subjects:")
    print("No.  Title                 Pairs  Grade")

    for i, subject in enumerate(subjects, start=1):
        title, pairs, grade = subject
        print(f"{i}.   {title:<20} {pairs:<6} {grade}")


def main():
    subjects = [
        ("Programming", 4, 10),
        ("English", 2, 9),
        ("Economics", 2, 8),
        ("Law", 3, 11),
        ("HotelBusiness", 3, 7)
    ]

    print_subjects(subjects)

    total_pairs = sum(subject[1] for subject in subjects)
    print("\nTotal pairs per week:", total_pairs)

    most_pairs = max(subjects, key=lambda subject: subject[1])
    lowest_grade = min(subjects, key=lambda subject: subject[2])

    print("Most pairs:", most_pairs[0])
    print("Lowest grade subject:", lowest_grade[0])

    titles = [subject[0] for subject in subjects]
    grades = [subject[2] for subject in subjects]

    print("Subject titles:", titles)
    print("Grades:", grades)
    print("Average grade:", f"{sum(grades) / len(grades):.2f}")

    print("Grades 10 and higher:")
    for subject in subjects:
        if subject[2] >= 10:
            print(subject[0])

    print("\nGrade histogram:")
    for title, pairs, grade in subjects:
        print(title, "#" * grade)

    lowest_index = grades.index(min(grades))
    title, pairs, grade = subjects[lowest_index]

    subjects[lowest_index] = (title, pairs, min(12, grade + 2))

    print("\nAfter retake:")
    print_subjects(subjects)


main()
