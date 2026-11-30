
name = "Oksana Makarchyk"
group = "I-23"

print(name, group)

attempts = 0

while True:
    score = int(input("Enter your score (0-100): "))
    attempts += 1

    if score < 0:
        print("Score cannot be negative")
    elif score > 100:
        print("Score is too big, maximum is 100")
    else:
        break

print("Accepted after", attempts, "attempts")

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

print("Grade:", grade)
