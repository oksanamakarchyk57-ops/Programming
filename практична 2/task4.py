
a = 15
b = 5
surname = "Makarchuk"
c = len(surname)

result1 = a > b
result2 = a >= b
result3 = 1 <= b <= 12

result4 = a < b
result5 = a == b
result6 = a != a

print("a =", a)
print("b =", b)
print("c =", c)

print(a, ">", b, "=", result1, type(result1))
print(a, ">=", b, "=", result2, type(result2))
print("1 <=", b, "<= 12 =", result3, type(result3))
print(a, "<", b, "=", result4, type(result4))
print(a, "==", b, "=", result5, type(result5))
print(a, "!=", a, "=", result6, type(result6))
