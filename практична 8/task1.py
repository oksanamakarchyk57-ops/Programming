
me = {
    "name": "Oksana",
    "surname": "Makarchyk",
    "group": "I-23",
    "city": "Lutsk",
    "birth_year": 2008,
    "hobbies": ["music", "reading", "programming"]
}

for key, value in me.items():
    print(key, ":", value)

print("Keys:", list(me.keys()))
print("Number of pairs:", len(me))

print("Group:", me["group"])
print("Email:", me.get("email", "unknown"))

me["email"] = "oksana@example.com"
me["city"] = "Kyiv"

removed_year = me.pop("birth_year")
print("Removed birth year:", removed_year)

print("Updated dictionary:", me)

print("Has phone:", "phone" in me)
