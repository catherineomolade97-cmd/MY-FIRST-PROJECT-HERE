"""
DTS 216 - Python for Data Science
Question 4: String/Type Manipulation
Question 5: Functions
"""
import math

# ---------------------------------------------------------
# 4a. The type() function
# ---------------------------------------------------------
# type() returns the data type (class) of an object. It is used to check
# what kind of value a variable holds, which is useful for debugging
# and for writing code that behaves differently depending on data type.

print("=" * 50)
print("4a. type() FUNCTION")
print("=" * 50)
print("type(10):", type(10))
print("type(10.5):", type(10.5))
print("type(True):", type(True))
print('type("hello"):', type("hello"))

# ---------------------------------------------------------
# 4b. Operator precedence
# ---------------------------------------------------------
# Python evaluates expressions using PEMDAS-like rules:
# Parentheses > Exponent (**) > Multiplication/Division > Addition/Subtraction
# For:  3 + 4 * 2 ** 2 - 1
#   Step 1: 2 ** 2 = 4          (exponent first)
#   Step 2: 4 * 4  = 16         (multiplication next)
#   Step 3: 3 + 16 - 1 = 18     (addition/subtraction, left to right)

print("\n" + "=" * 50)
print("4b. OPERATOR PRECEDENCE")
print("=" * 50)
expression_result = 3 + 4 * 2 ** 2 - 1
print("3 + 4 * 2 ** 2 - 1 =", expression_result)

# ---------------------------------------------------------
# 4c. break vs continue
# ---------------------------------------------------------
# continue skips the rest of the current loop iteration and moves to the
# next one. break exits the loop entirely, regardless of remaining iterations.

print("\n" + "=" * 50)
print("4c. BREAK VS CONTINUE")
print("=" * 50)

print("Loop using continue (skip 5):")
for i in range(1, 11):
    if i == 5:
        continue
    print(i, end=" ")
print()

print("\nLoop using break (stop at 5):")
for i in range(1, 11):
    if i == 5:
        break
    print(i, end=" ")
print()

# ---------------------------------------------------------
# 5a. What is a function?
# ---------------------------------------------------------
# A function is a named, reusable block of code that performs a specific
# task. It can accept inputs (parameters), process them, and return an
# output. Functions help avoid repeating code and make programs easier
# to read, test, and maintain.

# ---------------------------------------------------------
# 5b. String slicing
# ---------------------------------------------------------
# Syntax: string[start:stop:step]
#   start -> index to begin at (inclusive), default 0
#   stop  -> index to end before (exclusive), default end of string
#   step  -> how many characters to move each time, default 1
#   A negative step reverses direction.

print("\n" + "=" * 50)
print("5b. STRING SLICING")
print("=" * 50)

s = "Python Programming"
print("Original string:", s)
print('Slice "Python":', s[0:6])
print('Slice "Programming":', s[7:19])
print("Every second character:", s[::2])
print("String reversed:", s[::-1])

# ---------------------------------------------------------
# 5c. Using the math module
# ---------------------------------------------------------
print("\n" + "=" * 50)
print("5c. IMPORT MATH (math.pi)")
print("=" * 50)

radius = 4
area_of_circle = math.pi * radius ** 2
print("Value of math.pi:", math.pi)
print(f"Area of a circle with radius {radius}: {area_of_circle:.2f}")
