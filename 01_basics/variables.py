# ==========================================
# Creating variables
# ==========================================
name = "Alice"
age = 25
height = 1.68
is_student = True

print(name)
print(age)
print(height)
print(is_student)

# ==========================================
# Reassigning variables
# ==========================================
x = 5
print(x)  # 5

x = 10
print(x)  # 10

# ==========================================
# Multiple assignment
# ==========================================
a, b, c = 1, 2, 3
print(a, b, c)  # 1 2 3

# Same value to multiple variables
x = y = z = 0
print(x, y, z)  # 0 0 0

# ==========================================
# Unpacking a collection
# ==========================================
fruits = ["apple", "banana", "cherry"]
f1, f2, f3 = fruits
print(f1)  # apple
print(f2)  # banana
print(f3)  # cherry

# ==========================================
# Checking the type
# ==========================================
print(type(name))       # <class 'str'>
print(type(age))        # <class 'int'>
print(type(height))     # <class 'float'>
print(type(is_student)) # <class 'bool'>