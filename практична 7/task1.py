
grades = [10, 8, 11, 9, 12, 7, 10]
c = len(grades)

print("Grades:", grades)
print("Number of grades:", c)
print("Sum:", sum(grades))
print("Best grade:", max(grades))
print("Worst grade:", min(grades))

average = sum(grades) / c
print("Average:", f"{average:.2f}")

print("Sorted grades:", sorted(grades, reverse=True))
print("Original grades:", grades)

sorted_grades = sorted(grades)
print("Top 3:", sorted_grades[-3:][::-1])
print("Worst 3:", sorted_grades[:3])

worst_position = grades.index(min(grades)) + 1
print("Position of worst grade:", worst_position)

above_average = [grade for grade in grades if grade > average]
print("Above average:", above_average)
print("Count above average:", len(above_average))

print("Has 12:", 12 in grades)
print("Has 1:", 1 in grades)

grades.append(c % 12 + 1)
print("After append:", grades)

grades.insert(0, 12)
print("After insert:", grades)

grades.remove(min(grades))
print("After removing worst:", grades)

removed_grade = grades.pop()
print("Removed last grade:", removed_grade)
print("After pop:", grades)

print("Number of 12:", grades.count(12))

result = grades.sort()
print("Sort result:", result)
print("Sorted list:", grades)
