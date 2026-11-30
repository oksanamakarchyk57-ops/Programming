
name = "Oksana"
surname = "Makarchyk"


def get_initials(name: str, surname: str) -> str:
    return name[0].upper() + "." + surname[0].upper() + "."


def count_letters(text: str, letter: str = "a") -> int:
    """Return how many times letter occurs in text."""
    return text.lower().count(letter.lower())


def count_vowels(text: str) -> int:
    count = 0
    for letter in "aeiouy":
        count += count_letters(text, letter)
    return count


def reverse_text(text: str) -> str:
    result = ""
    for letter in text:
        result = letter + result
    return result


print(name, surname)
print("Initials:", get_initials(name, surname))

c = len(surname)
vowels = count_vowels(surname)
consonants = c - vowels

print("Letters in surname:", c)
print("Vowels:", vowels, "consonants:", consonants)

for letter in "aeiou":
    print(letter + ":", count_letters(surname, letter=letter))

print("Default letter 'a':", count_letters(surname))
print("Reversed surname:", reverse_text(surname))

print("Docstring:", count_letters.__doc__)
print("Annotations:", count_letters.__annotations__)
