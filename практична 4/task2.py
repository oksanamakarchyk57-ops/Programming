
name = "Oksana Makarchyk"
group = "I-23"

number = 15052008

print(name, group)
print("Enter an integer:", number)

if number <= 0:
    print("Enter a positive number")
else:
    temp = number
    count = 0
    total = 0
    maximum = 0
    minimum = 9
    reversed_number = 0

    while temp > 0:
        digit = temp % 10

        count += 1
        total += digit

        if digit > maximum:
            maximum = digit

        if digit < minimum:
            minimum = digit

        reversed_number = reversed_number * 10 + digit
        temp //= 10

    print("Digits:", count)
    print("Sum of digits:", total)
    print("Max digit:", maximum, "min digit:", minimum)
    print("Reversed:", reversed_number)
