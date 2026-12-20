# ==========================================
# For Loop
# ==========================================

# ==========================================
# 1. Loop over a range of numbers
# ==========================================
for i in range(5):
    print(i)              # 0 1 2 3 4

# range(start, stop)
for i in range(1, 6):
    print(i)              # 1 2 3 4 5

# range(start, stop, step)
for i in range(0, 10, 2):
    print(i)              # 0 2 4 6 8

# Countdown
for i in range(5, 0, -1):
    print(i)              # 5 4 3 2 1

# ==========================================
# 2. Loop over a string
# ==========================================
name = "Alice"
for letter in name:
    print(letter)

# ==========================================
# 3. Loop over a list
# ==========================================
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(fruit)

# ==========================================
# 4. For with break and continue
# ==========================================
for i in range(10):
    if i == 5:
        break
    print(i)              # 0 1 2 3 4

for i in range(5):
    if i == 2:
        continue
    print(i)              # 0 1 3 4

# ==========================================
# 5. For with else
# ==========================================
for i in range(3):
    print(i)
else:
    print("Loop finished.")   # runs after the loop ends normally

# ==========================================
# 6. Nested for loop
# ==========================================
for i in range(1, 4):
    for j in range(1, 4):
        print(i, "x", j, "=", i * j)