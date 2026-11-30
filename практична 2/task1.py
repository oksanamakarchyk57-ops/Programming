
day = 15
height = 1.70
name = "Oksana"
scholarship = True


print("day:", day, type(day))
print("height:", height, type(height))
print("name:", name, type(name))
print("scholarship:", scholarship, type(scholarship))


day = "п'ятнадцять"
scholarship = 1.5

print("\nПісля зміни:")
print("day:", day, type(day))
print("scholarship:", scholarship, type(scholarship))


try:
    print(day + 1)
except TypeError:
    print("Помилка: не можна додати число до рядка")
