# ==========================================
# Logical Operators
# ==========================================

a = True
b = False

print("a =", a, "b =", b)
print("a and b:", a and b)   # False  (both must be True)
print("a or b:", a or b)     # True   (at least one is True)
print("not a:", not a)       # False  (reverses the value)
print("not b:", not b)       # True

# ==========================================
# Truth table for and
# ==========================================
print(True and True)     # True
print(True and False)    # False
print(False and True)    # False
print(False and False)   # False

# ==========================================
# Truth table for or
# ==========================================
print(True or True)      # True
print(True or False)     # True
print(False or True)     # True
print(False or False)    # False

# ==========================================
# Practical examples
# ==========================================
age = 20
has_ticket = True

# Both conditions must be True
print("Can enter:", age >= 18 and has_ticket)   # True

# At least one condition must be True
print("Needs help:", age < 18 or not has_ticket)  # False

# Reversing a condition
print("No ticket:", not has_ticket)             # False

# ==========================================
# Combining comparison and logical operators
# ==========================================
score = 75
print("Passed:", score >= 50 and score <= 100)  # True

# Chained comparison (Python feature)
x = 15
print("Between 10 and 20:", 10 < x < 20)        # True
# same as: 10 < x and x < 20