
a = 10.0
operation = "+"
b = 3.0

if operation == "+":
    result = a + b
elif operation == "-":
    result = a - b
elif operation == "*":
    result = a * b
elif operation == "**":
    result = a ** b
elif operation in ["/", "//", "%"]:
    if b == 0:
        print("Error: division by zero")
        result = None
    elif operation == "/":
        result = a / b
    elif operation == "//":
        result = a // b
    else:
        result = a % b
else:
    print("Unknown operation")
    result = None

if result is not None:
    print(f"{a} {operation} {b} = {result:.4f}")
