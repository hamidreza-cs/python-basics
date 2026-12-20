# ==========================================
# Comparison Operators
# ==========================================

a = 10
b = 5

print("a =", a, "b =", b)
print("a == b:", a == b)    # False  (equal)
print("a != b:", a != b)    # True   (not equal)
print("a > b:", a > b)      # True   (greater than)
print("a < b:", a < b)      # False  (less than)
print("a >= b:", a >= b)    # True   (greater than or equal)
print("a <= b:", a <= b)    # False  (less than or equal)

# ==========================================
# Comparing strings
# ==========================================
print("apple" == "apple")   # True
print("apple" == "Apple")   # False (case-sensitive)
print("a" < "b")            # True  (alphabetical order)
print("abc" < "abd")        # True

# ==========================================
# Comparing numbers of different types
# ==========================================
print(5 == 5.0)             # True  (int and float with same value)
print(5 < 5.5)              # True

# ==========================================
# Assignment vs comparison (important!)
# ==========================================
x = 5       # assignment: x gets the value 5
print(x == 5)   # comparison: is x equal to 5? → True
# print(x = 5)  # SyntaxError: cannot use = inside print like this