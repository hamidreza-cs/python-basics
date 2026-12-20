# ==========================================
# Type Casting (Converting between types)
# ==========================================

# ==========================================
# 1. Implicit casting (Python does it automatically)
# ==========================================
x = 5       # int
y = 2.5     # float

result = x + y
print(result)        # 7.5
print(type(result))  # <class 'float'> (int converted to float automatically)

# ==========================================
# 2. Explicit casting (you do it manually)
# ==========================================

# int() - converts to integer
print(int(3.9))      # 3     (decimal part is cut off, NOT rounded)
print(int("10"))     # 10    (string to int)
print(int(True))     # 1     (True becomes 1)

# float() - converts to float
print(float(5))      # 5.0
print(float("3.14")) # 3.14
print(float(True))   # 1.0

# str() - converts to string
print(str(25))       # "25"
print(str(3.14))     # "3.14"
print(str(True))     # "True"

# bool() - converts to boolean
print(bool(1))       # True
print(bool(0))       # False
print(bool(""))      # False  (empty string)
print(bool("hello")) # True   (non-empty string)

# ==========================================
# Practical examples
# ==========================================

# Example 1: Adding a number to a string (error!)
num = 5
text = "10"

# print(num + text)  # ❌ TypeError: can't add int and str
print(num + int(text))  # 15  (convert text to int first)

# Example 2: Converting to string for printing
age = 25
print("I am " + str(age) + " years old")  # I am 25 years old

# Example 3: Converting float to int
price = 19.99
print(int(price))    # 19  (decimal part removed)