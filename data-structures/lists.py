# ==========================================
# Lists
# ==========================================

# ==========================================
# 1. Creating a list
# ==========================================
fruits = ["apple", "banana", "cherry"]
numbers = [1, 2, 3, 4, 5]
mixed = [1, "hello", True, 3.14]

print(fruits)     # ['apple', 'banana', 'cherry']
print(numbers)    # [1, 2, 3, 4, 5]
print(mixed)      # [1, 'hello', True, 3.14]

# ==========================================
# 2. Accessing items (indexing)
# ==========================================
print(fruits[0])      # apple   (first item)
print(fruits[1])      # banana
print(fruits[-1])     # cherry  (last item)
print(fruits[-2])     # banana

# ==========================================
# 3. Slicing
# ==========================================
print(fruits[0:2])    # ['apple', 'banana']
print(fruits[1:])     # ['banana', 'cherry']
print(fruits[:2])     # ['apple', 'banana']
print(fruits[::2])    # ['apple', 'cherry']  (every 2nd item)

# ==========================================
# 4. Changing items
# ==========================================
fruits[1] = "orange"
print(fruits)         # ['apple', 'orange', 'cherry']

# ==========================================
# 5. List methods
# ==========================================
fruits = ["apple", "banana", "cherry"]

fruits.append("mango")        # add at the end
print(fruits)                 # ['apple', 'banana', 'cherry', 'mango']

fruits.insert(1, "kiwi")      # insert at index 1
print(fruits)                 # ['apple', 'kiwi', 'banana', 'cherry', 'mango']

fruits.remove("banana")       # remove by value
print(fruits)                 # ['apple', 'kiwi', 'cherry', 'mango']

fruits.pop()                  # remove last item
print(fruits)                 # ['apple', 'kiwi', 'cherry']

fruits.pop(0)                 # remove by index
print(fruits)                 # ['kiwi', 'cherry']

print(len(fruits))            # 2
print(fruits.index("kiwi"))   # 0
print("cherry" in fruits)     # True

fruits.sort()
print(fruits)                 # ['cherry', 'kiwi']

fruits.reverse()
print(fruits)                 # ['kiwi', 'cherry']

# ==========================================
# 6. Looping through a list
# ==========================================
for fruit in fruits:
    print(fruit)

# ==========================================
# 7. List comprehension
# ==========================================
squares = [x ** 2 for x in range(5)]
print(squares)                # [0, 1, 4, 9, 16]

evens = [x for x in range(10) if x % 2 == 0]
print(evens)                  # [0, 2, 4, 6, 8]