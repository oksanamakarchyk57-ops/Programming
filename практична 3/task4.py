
score = 85
missed = 2

if score < 0 or score > 100:
    print("Error: invalid score")
else:
    if score >= 90:
        grade = "A"
    elif score >= 82:
        grade = "B"
    elif score >= 74:
        grade = "C"
    elif score >= 64:
        grade = "D"
    elif score >= 60:
        grade = "E"
    else:
        grade = "F"

    if missed > 16 * 0.3:
        print("Warning: not admitted due to absences")

    if score >= 60 and missed <= 16 * 0.3:
        result = "passed"
    else:
        result = "failed"

    print("Score:", score)
    print("Grade:", grade)
    print("Result:", result)
