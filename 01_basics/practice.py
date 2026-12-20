# ==========================================
# Practice: Basics
# ==========================================

# ==========================================
# Exercise 1: Print a simple profile
# ==========================================
name = "Alice"
age = 25
city = "Tehran"

print("Name:", name)
print("Age:", age)
print("City:", city)

# ==========================================
# Exercise 2: Calculate age next year
# ==========================================
current_age = 25
next_year_age = current_age + 1
print("Next year you will be", next_year_age)

# ==========================================
# Exercise 3: Convert and combine
# ==========================================
number_text = "10"
number = int(number_text)
print(number + 5)  # 15

# ==========================================
# Exercise 4: Print with sep and end
# ==========================================
print("2026", "12", "19", sep="-")
print("Loading", end="...")
print("Done")

# ==========================================
# Exercise 5: Interactive profile (input)
# ==========================================
user_name = input("Enter your name: ")
user_age = int(input("Enter your age: "))
user_city = input("Enter your city: ")

print("--- Profile ---")
print("Name:", user_name)
print("Age:", user_age)
print("City:", user_city)
print("Next year:", user_age + 1)