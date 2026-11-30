
name = input("Oksana: ")
age = int(input("18: "))

age_range = 18 <= age <= 60
even = age % 2 == 0

both = age_range and even
one = age_range or even

print("\nІм'я:", name)
print("Вік:", age)
print("Вік від 18 до 60:", age_range)
print("Вік парний:", even)
print("Обидві умови виконуються:", both)
print("Хоча б одна умова виконується:", one)
print("Років до 60:", 60 - age)
