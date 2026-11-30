
name = "Oksana"
surname = "Makarchyk"

full_name = name + surname

vowels = 0
consonants = 0

for letter in full_name.lower():
    if letter in "aeiouy":
        vowels += 1
    else:
        consonants += 1

print(name, surname)
print("Vowels:", vowels)
print("Consonants:", consonants)
print("Total letters:", len(full_name))
