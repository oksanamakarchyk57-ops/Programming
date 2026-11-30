
name = "Oksana Makarchyk"
group = "I-23"

d = 15
c = 8

n = d * c

print(name, group)
print("Number:", n)

count = 0
total = 0

print("Divisors:", end=" ")

for i in range(1, n + 1):
    if n % i == 0:
        print(i, end=" ")
        count += 1
        total += i

print()
print("Count of divisors:", count)
print("Sum of divisors:", total)

for i in range(2, n):
    if n % i == 0:
        print("Number is not prime")
        break
else:
    print("Number is prime")

primes = []
for number in range(2, n + 1):
    for i in range(2, number):
        if number % i == 0:
            break
    else:
        primes.append(number)

print("Prime numbers:", primes)
print("Count of prime numbers:", len(primes))
