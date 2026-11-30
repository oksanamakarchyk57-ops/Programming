
def count_subjects(schedule):
    result = {}

    for subjects in schedule.values():
        for subject in subjects:
            result[subject] = result.get(subject, 0) + 1

    return result


def main():
    schedule = {
        "Mon": ["Programming", "English", "Math"],
        "Tue": ["Economics", "Programming"],
        "Wed": ["English", "Law", "Programming"],
        "Thu": ["Math", "Economics"],
        "Fri": ["Law", "English"]
    }

    print("Weekly schedule:")
    print("Day    Pairs    Subjects")

    for day, subjects in schedule.items():
        print(f"{day:<6} {len(subjects):<8} {', '.join(subjects)}")

    total = sum(len(subjects) for subjects in schedule.values())
    print("\nTotal pairs:", total)

    busiest_day = max(schedule, key=lambda day: len(schedule[day]))
    print("Busiest day:", busiest_day)

   
    all_subjects = set()

    for subjects in schedule.values():
        all_subjects.update(subjects)

    print("Unique subjects:", all_subjects)
    print("Number of unique subjects:", len(all_subjects))

   
    monday = set(schedule["Mon"])
    wednesday = set(schedule["Wed"])

    print("In Monday and Wednesday:", monday & wednesday)
    print("Only in Monday:", monday - wednesday)


    counts = count_subjects(schedule)
    print("\nSubject counts:", counts)

  
    rating = sorted(counts.items(), key=lambda item: item[1], reverse=True)

    print("\nSubject rating:")
    for number, (subject, count) in enumerate(rating, start=1):
        print(f"{number}. {subject} - {count} pairs")


main()
