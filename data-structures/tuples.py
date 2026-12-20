# ==========================================
# Tuples
# ==========================================

# ==========================================
# 1. Creating a tuple
# ==========================================
coordinates = (10, 20)
colors = ("red", "green", "blue")
single = (5,)          # single-item tuple needs a comma

print(coordinates)     # (10, 20)
print(colors)          # ('red', 'green', 'blue')
print(single)          # (5,)

# ==========================================
# 2. Accessing items
# ==========================================
print(colors[0])       # red
print(colors[-1])      # blue
print(colors[0:2])     # ('red', 'green')

# ==========================================
# 3. Tuples are immutable
# ==========================================
# colors[0] = "yellow"   # ❌ TypeError: 'tuple' object does not support item assignment

# ==========================================
# 4. Unpacking
# ==========================================
point = (3, 7)
x, y = point
print(x)               # 3
print(y)               # 7

# ==========================================
# 5. Tuple methods
# ==========================================
numbers = (1, 2, 3, 2, 1)
print(numbers.count(2))   # 2
print(numbers.index(3))   # 2
print(len(numbers))       # 5

# ==========================================
# 6. Looping through a tuple
# ==========================================
for color in colors:
    print(color)

# ==========================================
# 7. Converting between list and tuple
# ==========================================
my_list = list(colors)
print(my_list)         # ['red', 'green', 'blue']

my_tuple = tuple(my_list)
print(my_tuple)        # ('red', 'green', 'blue')