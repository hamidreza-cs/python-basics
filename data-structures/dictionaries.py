# ==========================================
# Dictionaries
# ==========================================

# ==========================================
# 1. Creating a dictionary
# ==========================================
person = {
    "name": "Alice",
    "age": 25,
    "city": "Tehran"
}

print(person)

# ==========================================
# 2. Accessing values
# ==========================================
print(person["name"])        # Alice
print(person["age"])         # 25
print(person.get("city"))    # Tehran
print(person.get("job", "N/A"))  # N/A (default if key not found)

# ==========================================
# 3. Changing and adding values
# ==========================================
person["age"] = 26
print(person["age"])         # 26

person["job"] = "Developer"  # add new key
print(person)

# ==========================================
# 4. Removing items
# ==========================================
person.pop("city")
print(person)                # 'city' removed

person.popitem()             # removes the last inserted item
print(person)

# ==========================================
# 5. Dictionary methods
# ==========================================
person = {"name": "Alice", "age": 25, "city": "Tehran"}

print(person.keys())         # dict_keys(['name', 'age', 'city'])
print(person.values())       # dict_values(['Alice', 25, 'Tehran'])
print(person.items())        # dict_items([('name', 'Alice'), ('age', 25), ('city', 'Tehran')])

print("name" in person)      # True
print(len(person))           # 3

# ==========================================
# 6. Looping through a dictionary
# ==========================================
for ke3y in person:
    print(ke3y, ":", person[ke3y])

for key, value in person.items():
    print(key, "->", value)

# ==========================================
# 7. Updating a dictionary
# ==========================================
person.update({"age": 27, "country": "Iran"})
print(person)