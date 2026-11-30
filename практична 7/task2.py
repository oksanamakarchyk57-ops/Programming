
letters = list("makarchyk")
c = len(letters)

print("Letters:", letters)
print("Length:", c)

print("First letter:", letters[0])
print("Middle letter:", letters[c // 2])
print("Last letter:", letters[-1])
print("Last letter another way:", letters[c - 1])

print("First three:", letters[:3])
print("Without first three:", letters[3:])
print("Every second letter:", letters[::2])
print("Reversed:", letters[::-1])
print("Last two:", letters[-2:])
print("Five letters from position c:", letters[c:c + 5])

unique = []

for letter in letters:
    if letter not in unique:
        unique.append(letter)

print("Unique letters:", unique)

repeated = False

for letter in unique:
    count = letters.count(letter)
    if count > 1:
        print(f"Letter {letter} repeats {count} times")
        repeated = True

if not repeated:
    print("No repeated letters")

print("Alphabetical order:", sorted(letters))
