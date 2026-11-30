day = 12

positive = day > 0
even = day % 2 == 0
result = positive and even

print("Перше число:", day)
print("Число додатне:", positive)
print("Число парне:", even)
print("Обидві умови виконуються:", result)

month = 1
number = day * month

positive2 = number > 0
even2 = number % 2 == 0
result2 = positive2 and even2

print("\nДруге число:", number)
print("Число додатне:", positive2)
print("Число парне:", even2)
print("Обидві умови виконуються:", result2)
