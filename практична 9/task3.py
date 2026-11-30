
about = "I study programming at college and I enjoy learning new things."

words = about.split()

print("Sentence:", about)
print("Number of words:", len(words))

longest_word = max(words, key=len)
print("Longest word:", longest_word)

print("Words reversed:", " ".join(words[::-1]))


print("Letter a:", about.lower().count("a"))


print("Title:", about.title())
print("With underscores:", about.replace(" ", "_"))



def is_palindrome(text):
    text = text.replace(" ", "").lower()
    return text == text[::-1]


print("Oksana is palindrome:", is_palindrome("Oksana"))
print("Never odd or even:", is_palindrome("Never odd or even"))


def caesar(text, shift):
    result = ""

    for char in text:
        if char.isalpha() and char.isascii():
            start = ord("A") if char.isupper() else ord("a")
            new_char = chr((ord(char) - start + shift) % 26 + start)
            result += new_char
        else:
            result += char

    return result


name = "Oksana"
day = 3

encrypted = caesar(name, day)
decrypted = caesar(encrypted, -day)

print("Original name:", name)
print("Encrypted:", encrypted)
print("Decrypted:", decrypted)
