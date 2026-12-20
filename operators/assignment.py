# ==========================================
# Assignment Operators
# ==========================================

# Basic assignment
x = 10
print("x =", x)          # 10

# ==========================================
# Compound assignment operators
# ==========================================

# +=  (add and assign)
x += 5                   # same as: x = x + 5
print("x += 5  ->", x)   # 15

# -=  (subtract and assign)
x -= 3                   # same as: x = x - 3
print("x -= 3  ->", x)   # 12

# *=  (multiply and assign)
x *= 2                   # same as: x = x * 2
print("x *= 2  ->", x)   # 24

# /=  (divide and assign)
x /= 4                   # same as: x = x / 4
print("x /= 4  ->", x)   # 6.0

# //= (floor divide and assign)
x //= 2                  # same as: x = x // 2
print("x //= 2 ->", x)   # 3.0

# %=  (modulus and assign)
x %= 2                   # same as: x = x % 2
print("x %= 2  ->", x)   # 1.0

# **= (exponent and assign)
x **= 3                  # same as: x = x ** 3
print("x **= 3 ->", x)   # 1.0

# ==========================================
# Practical examples
# ==========================================

# Counting
count = 0
count += 1
count += 1
count += 1
print("Count:", count)   # 3

# Accumulating a total
total = 0
total += 25
total += 50
total += 75
print("Total:", total)   # 150

# Updating a score
score = 100
score -= 10              # lose 10 points
score *= 2               # double the score
print("Score:", score)   # 180