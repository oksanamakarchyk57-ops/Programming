
name = "Oksana Makarchyk"
group = "I-23"

d = 15
c = 8

print(name, group)

count = 0
total = 0
product = 1
even = 0
odd = 0

print("Numbers from", d, "to 31:", end=" ")

for i in range(d, 32):
    print(i, end=" ")
    count += 1
    total += i
    product *= i

    if i % 2 == 0:
        even += 1
    else:
        odd += 1

print()
print("Count:", count)
print("Sum:", total)
print("Product:", product)
print("Average:", round(total / count, 2))
print("Even:", even, "odd:", odd)

# while version
count = 0
total = 0
product = 1
i = d

while i <= 31:
    count += 1
    total += i
    product *= i
    i += 1

print("\nWhile version:")
print("Count:", count)
print("Sum:", total)
print("Product:", product)
print("Average:", round(total / count, 2))

print("Countdown:", end=" ")
for i in range(c, 0, -1):
    print(i, end=" ")
