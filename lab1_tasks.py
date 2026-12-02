from math import inf

# ==========================================
# 1 & 2. Variables and Multiple Assignment
# ==========================================
counter = 100
miles = 1000.0
name = "John"

print("--- 1. Variables ---")
print(counter)
print(miles)
print(name)

a = b = c = 1
x_val, y_val, z_val = 1, 2, "john"
print("Multiple assignment:", a, b, c, "|", x_val, y_val, z_val)


# ==========================================
# 4. Numbers and Basic Math
# ==========================================
a = 5
b = 4.56

print("\n--- 4. Numbers & Math ---")
print("5 * a =", 5 * a)
print("a / 2 =", a / 2)
print("a ** 2 =", a ** 2)


# ==========================================
# 5. Strings, Slicing, Formatting & Methods
# ==========================================
text = "Hello World!"

print("\n--- 5. Strings ---")
print(text)
print(text[0])
print(text[2:5])
print(text[2:])
print(text * 2)
print(text + "TEST")

# Updating a string (strings are immutable, so we slice and concatenate)
var1 = "Hello World!"
print("Updated String :", var1[:6] + "Python")

# String formatting with %
print("My name is %s and weight is %d kg!" % ("Abay", 55))

# Built-in string methods
sample = "this is string example ... wow!!!"
print("capitalize():", sample.capitalize())
print("count('s'):", sample.count("s"))
print("find('example'):", sample.find("example"))
print("lower():", "THIS IS STRING EXAMPLE ... WOW!!!".lower())
print("replace('is', 'was'):", sample.replace("is", "was"))
print("swapcase():", sample.swapcase())
print("title():", sample.title())


# ==========================================
# 6 & 7. Lists and List Methods
# ==========================================
my_list = ["abcd", 786, 2.23, "john", 70.2]
tinylist = [123, "john"]

print("\n--- 6 & 7. Lists ---")
print(my_list)
print(my_list[0])
print(my_list[1:3])
print(my_list[2:])
print(tinylist * 2)
print(my_list + tinylist)

subjects = ["physics", "chemistry", 1997, 2000]
subjects.append("maths")
print("After append:", subjects)

del subjects[2]
print("After del index 2:", subjects)

print("'physics' in subjects:", "physics" in subjects)
print("'english' in subjects:", "english" in subjects)
print("Length:", len(subjects))
print("Count of 'physics':", subjects.count("physics"))

popped_item = subjects.pop()
print("Popped item:", popped_item, "| List now:", subjects)

subjects.insert(2, "maths")
print("After insert at index 2:", subjects)

subjects.remove("chemistry")
print("After remove 'chemistry':", subjects)

subjects.reverse()
print("After reverse:", subjects)


# ==========================================
# 8. Tuples (Immutable Sequences)
# ==========================================
my_tuple = ("abcd", 786, 2.23, "john", 70.2)
mutable_list = ["abcd", 786, 2.23, "john", 70.2]

print("\n--- 8. Tuples ---")
print("Tuple:", my_tuple)
mutable_list[2] = 1000
print("Updated list:", mutable_list)
# Note: my_tuple[2] = 1000 raises TypeError because tuples are immutable


# ==========================================
# 9. Conditional Branches & Loops
# ==========================================
print("\n--- 9. Conditionals & Loops ---")

# Ternary operator
age = 15
status = "kid" if age < 18 else "adult"
print("Age status:", status)

# Loop over list of values
for val in [5, 4, 3, 2, 1]:
    print(val)
print("Done")

# Loop over student names
students = ["Ram", "Vijay", "Nithya", "Anu", "Ramesh", "suja"]
for student in students:
    print("Hello:", student)
print("done")

# range() loop with condition
for i in range(5):
    print(i)
    if i > 2:
        print("Bigger than 2")
    print("Done with i", i)

# Factors of a number (example uses 10)
num_to_factor = 10
print(f"Factors of {num_to_factor}:")
for i in range(1, num_to_factor + 1):
    if num_to_factor % i == 0:
        print(i)

# Largest, smallest, count, sum, average, and filtering on an array
nums = [9, 41, 12, 3, 74, 15]

largest = -inf
smallest = inf
for n in nums:
    if n > largest:
        largest = n
    if n < smallest:
        smallest = n

count = len(nums)
total = sum(nums)
avg = total / count if count > 0 else 0

print("Largest:", largest)
print("Smallest:", smallest)
print("Count:", count)
print("Sum:", total)
print("Average:", avg)

print("Numbers greater than 20:")
for n in nums:
    if n > 20:
        print(n)