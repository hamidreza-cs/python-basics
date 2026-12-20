# ==========================================
# Practice: Control Structures
# ==========================================

# ==========================================
# Exercise 1: Check if a number is positive, negative, or zero
# ==========================================
number = 7

if number > 0:
    print(number, "is positive")
elif number < 0:
    print(number, "is negative")
else:
    print(number, "is zero")

# ==========================================
# Exercise 2: Print numbers 1 to 5 with a while loop
# ==========================================
i = 1
while i <= 5:
    print(i)
    i += 1

# ==========================================
# Exercise 3: Print even numbers from 1 to 10 with a for loop
# ==========================================
for i in range(1, 11):
    if i % 2 == 0:
        print(i)

# ==========================================
# Exercise 4: Sum of numbers from 1 to 100
# ==========================================
total = 0
for i in range(1, 101):
    total += i
print("Sum 1..100:", total)   # 5050

# ==========================================
# Exercise 5: Countdown with for loop
# ==========================================
for i in range(5, 0, -1):
    print(i)
print("Go!")

# ==========================================
# Exercise 6: FizzBuzz (classic)
# ==========================================
for i in range(1, 16):
    if i % 3 == 0 and i % 5 == 0:
        print("FizzBuzz")
    elif i % 3 == 0:
        print("Fizz")
    elif i % 5 == 0:
        print("Buzz")
    else:
        print(i)

# ==========================================
# Exercise 7: Multiplication table
# ==========================================
number = 3
for i in range(1, 11):
    print(number, "x", i, "=", number * i)