grades_text = "95, 88, 100, 73, 81"

grades = [int(x) for x in grades_text.split(", ")]

print("Grades:", grades)
print("Average:", f"{sum(grades) / len(grades):.2f}")
print("Highest:", max(grades))
print("Lowest:", min(grades))

print("Joined grades:", " | ".join(map(str, grades)))

subjects_text = "Programming, English, Economics, Law, Design"
subjects = subjects_text.split(", ")

print("\nNo.  Subject              Grade")
for number, (subject, grade) in enumerate(zip(subjects, grades), start=1):
    print(f"{number:<5}{subject:<21}{grade}")

longest = max(subjects, key=len)

print("\nLongest subject:", longest)
print("Number of characters:", len(longest))
