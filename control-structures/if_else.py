# ==========================================
# If / Elif / Else
# ==========================================

# ==========================================
# 1. Basic if
# ==========================================
age = 20

if age >= 18:
    print("You are an adult.")

# ==========================================
# 2. If / else
# ==========================================
temperature = 30

if temperature > 25:
    print("It's hot outside.")
else:
    print("It's not that hot.")

# ==========================================
# 3. If / elif / else
# ==========================================
score = 75

if score >= 90:
    print("Grade: A")
elif score >= 75:
    print("Grade: B")
elif score >= 50:
    print("Grade: C")
else:
    print("Grade: F")

# ==========================================
# 4. Nested if
# ==========================================
age = 22
has_ticket = True

if age >= 18:
    if has_ticket:
        print("You can enter.")
    else:
        print("You need a ticket.")
else:
    print("You are too young.")

# ==========================================
# 5. Combining conditions with and / or
# ==========================================
age = 22
has_ticket = True

if age >= 18 and has_ticket:
    print("Welcome!")
else:
    print("Access denied.")

# ==========================================
# 6. Ternary (one-line if)
# ==========================================
number = 10
result = "even" if number % 2 == 0 else "odd"
print(number, "is", result)   # 10 is even