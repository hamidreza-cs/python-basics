# ==========================================
# While Loop
# ==========================================

# ==========================================
# 1. Basic while loop
# ==========================================
count = 1

while count <= 5:
    print("Count:", count)
    count += 1

print("Loop finished.")

# ==========================================
# 2. While with break
# ==========================================
count = 1

while True:
    print("Count:", count)
    if count == 3:
        break          # exit the loop
    count += 1

# ==========================================
# 3. While with continue
# ==========================================
count = 0

while count < 5:
    count += 1
    if count == 3:
        continue       # skip this iteration
    print("Count:", count)

# ==========================================
# 4. While with else
# (else runs if the loop ends normally, not via break)
# ==========================================
count = 1

while count <= 3:
    print("Count:", count)
    count += 1
else:
    print("Loop ended normally.")

# ==========================================
# 5. Practical example: sum of numbers
# ==========================================
total = 0
number = 1

while number <= 10:
    total += number
    number += 1

print("Sum from 1 to 10:", total)   # 55