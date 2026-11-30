
a = float(input("10: "))
b = float(input("90: "))

print(a, "+", b, "=", a + b)
print(a, "-", b, "=", a - b)
print(a, "*", b, "=", a * b)

if b != 0:
    print(a, "/", b, "=", a / b)
    print(a, "//", b, "=", a // b)
    print(a, "%", b, "=", a % b)
else:
    print("На нуль ділити не можна")

print(a, "**", b, "=", a ** b)
