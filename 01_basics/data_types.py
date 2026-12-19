# ==========================================
# Basic data types in Python
# ==========================================

# 1. int (integer)
age = 25
print(age)
print(type(age))        # <class 'int'>

# 2. float (floating point number)
height = 1.75
price = 19.99
print(height)
print(type(height))     # <class 'float'>

# 3. str (string)
name = "Alice"
message = 'Hello, world!'
print(name)
print(type(name))       # <class 'str'>

# 4. bool (boolean)
is_student = True
is_logged_in = False
print(is_student)
print(type(is_student)) # <class 'bool'>

# ==========================================
# Other built-in data types (overview)
# ==========================================

# list - ordered, changeable, allows duplicates
fruits = ["apple", "banana", "cherry"]
print(fruits)
print(type(fruits))     # <class 'list'>

# tuple - ordered, unchangeable
coordinates = (10, 20)
print(coordinates)
print(type(coordinates)) # <class 'tuple'>

# set - unordered, unchangeable, no duplicates
unique_numbers = {1, 2, 3, 3}
print(unique_numbers)   # {1, 2, 3}
print(type(unique_numbers)) # <class 'set'>

# dict - key-value pairs
person = {"name": "Alice", "age": 25}
print(person)
print(type(person))     # <class 'dict'>

# ==========================================
# Checking the type of a value
# ==========================================
print(type(42))         # <class 'int'>
print(type(3.14))       # <class 'float'>
print(type("hello"))    # <class 'str'>
print(type(True))       # <class 'bool'>
