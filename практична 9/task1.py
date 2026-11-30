full_name = " mAKARCHYK   oKSANA   YOURPATRONYMIC "

full_name = " ".join(full_name.split()).title()

print("Full name:", full_name)
print("Length:", len(full_name))


surname, name, patronymic = full_name.split()

print("First letter:", surname[0])
print("Last letter:", surname[-1])
print("Surname reversed:", surname[::-1])

print("Short name:", f"{surname} {name[0]}. {patronymic[0]}.")
print("Initials:", surname[0] + name[0] + patronymic[0])

vowels = "aeiouy"
vowel_count = sum(1 for letter in full_name.lower() if letter in vowels)
print("Vowels:", vowel_count)

group = "I-23"
position = group.find("-")

before_dash = group[:position]
after_dash = group[position + 1:]

print("Before dash:", before_dash)
print("After dash:", after_dash)
print("Is number:", after_dash.isdigit())


login = name[0].lower() + "." + surname.lower()
email = login + "@student.edu.ua"

print("Login:", login)
print("Email:", email)
