# ==========================================
# Input and Output
# ==========================================

# ==========================================
# 1. output with print()
# ==========================================
print("Hello, world!")

# print multiple values (separated by space by default)
name = "Alice"
age = 25
print("Name:", name, "Age:", age)  # Name: Alice Age: 25

# sep - changes the separator between values
print("apple", "banana", "cherry", sep=", ")  # apple, banana, cherry

# end - changes what comes at the end (default is newline "\n")
print("Hello", end=" ")
print("World")  # Hello World

# ==========================================
# 2. input from the user
# ==========================================
# input() always returns a string
username = input("Enter your name: ")
print("Hello,", username)

# ==========================================
# 3. Converting input to numbers
# ==========================================
age_text = input("Enter your age: ")
age = int(age_text)          # convert string to int
print("Next year you will be", age + 1)

# shorter version
height = float(input("Enter your height: "))
print("Your height is", height)