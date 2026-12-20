# ==========================================
# Practice: Data Structures
# ==========================================

# ==========================================
# Exercise 1: List operations
# ==========================================
numbers = [5, 2, 8, 1, 9]
numbers.append(3)
numbers.sort()
print("Sorted numbers:", numbers)

# ==========================================
# Exercise 2: List comprehension
# ==========================================
numbers = [1, 2, 3, 4, 5, 6]
squares = [x ** 2 for x in numbers]
print("Squares:", squares)

# ==========================================
# Exercise 3: Tuple unpacking
# ==========================================
point = (10, 20)
x, y = point
print("x =", x, "y =", y)

# ==========================================
# Exercise 4: Remove duplicates with set
# ==========================================
names = ["Ali", "Sara", "Ali", "Reza", "Sara"]
unique_names = list(set(names))
print("Unique names:", unique_names)

# ==========================================
# Exercise 5: Dictionary operations
# ==========================================
student = {
    "name": "Ali",
    "age": 20,
    "grades": [18, 16, 20]
}

print("Student:", student["name"])
print("Average:", sum(student["grades"]) / len(student["grades"]))

# ==========================================
# Exercise 6: Loop through dictionary
# ==========================================
for key, value in student.items():
    print(key, ":", value)