
name = input("Oksana: ")
age = int(input("18: "))

if not name:
    print("Name is empty. Using Anonymous.")
    name = "Anonymous"

if age < 0:
    category = "invalid value"
elif age <= 6:
    category = "child"
elif age <= 17:
    category = "schoolchild"
elif age <= 64:
    category = "adult"
else:
    category = "senior"

print("Hello,", name + "! Your category is:", category)
