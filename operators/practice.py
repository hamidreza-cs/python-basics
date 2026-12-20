# ==========================================
# Practice: Operators
# ==========================================

# ==========================================
# Exercise 1: Arithmetic
# ==========================================
a = 15
b = 4

print("a =", a, "b =", b)
print("Addition:", a + b)          # 19
print("Subtraction:", a - b)       # 11
print("Multiplication:", a * b)    # 60
print("Division:", a / b)          # 3.75
print("Floor division:", a // b)   # 3
print("Modulus:", a % b)           # 3
print("Exponentiation:", a ** b)   # 50625

# ==========================================
# Exercise 2: Even or odd
# ==========================================
number = 8
print("Number:", number)
print("Is even:", number % 2 == 0)  # True

# ==========================================
# Exercise 3: Comparison
# ==========================================
x = 10
y = 20
print("x < y:", x < y)      # True
print("x == y:", x == y)    # False
print("x != y:", x != y)    # True
print("x >= 10:", x >= 10)  # True

# ==========================================
# Exercise 4: Logical
# ==========================================
age = 22
has_id = True
print("Can enter:", age >= 18 and has_id)  # True
print("Is minor:", age < 18)               # False

# ==========================================
# Exercise 5: Assignment shortcuts
# ==========================================
score = 100
print("Start score:", score)   # 100

score += 10                    # bonus
print("After bonus:", score)   # 110

score -= 15                    # penalty
print("After penalty:", score) # 95

score *= 2                     # double
print("After double:", score)  # 190

# ==========================================
# Exercise 6: Combine everything
# ==========================================
price = 50
quantity = 3
total = price * quantity

discount = 20
final_price = total - discount

print("Total:", total)             # 150
print("Final price:", final_price) # 130

# Check if final price is above 100 and less than 200
print("In range:", 100 < final_price < 200)  # True