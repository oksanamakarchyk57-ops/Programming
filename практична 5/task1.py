
name = "Oksana"
surname = "Makarchyk"
group = "I-23"
year = 2008

def print_card():
    print("Name:", name, surname)
    print("Group:", group)
    print("Birth year:", year)

print(name, surname, group)

print("--- no parameters, call 1 ---")
print_card()

print("--- no parameters, call 2 ---")
print_card()

print("--- no parameters, call 3 ---")
print_card()


def print_card_args(name, surname, group="I-23", year=2008):
    print(name, surname + ",", group + ",", year)


print("--- positional arguments ---")
print_card_args("Oksana", "Makarchyk", "I-23", 2008)

print("--- keyword arguments ---")
print_card_args(year=2008, group="I-23",
                surname="Makarchyk", name="Oksana")

print("--- mixed arguments ---")
print_card_args("Oksana", "Makarchyk", year=2008, group="I-23")

print("--- default group ---")
print_card_args("Oksana", "Makarchyk", year=2008)
