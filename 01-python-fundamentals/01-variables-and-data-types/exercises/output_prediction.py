
"""
====================================================
            PREDICT THE OUTPUT
====================================================

Objective:
Understand Python data types and type conversion.

Topics Covered:
- Variables
- Data Types
- type()
- Type Conversion
- Arithmetic Operations

====================================================
"""

# 1. CREATE VARIABLES

a = 100          # Integer
b = "200"        # String
c = 50.5         # Float
d = True         # Boolean


# 2. CHECK DATA TYPES

print("========== ORIGINAL DATA TYPES ==========")

print("a:", type(a))
print("b:", type(b))
print("c:", type(c))
print("d:", type(d))


# 3. CONVERT STRING INTO INTEGER

converted_b = int(b)

print("\n========== TYPE CONVERSION ==========")

print("Original value:", b)
print("Converted value:", converted_b)
print("Converted type:", type(converted_b))


# 4. ADD TWO INTEGER VALUES

result = a + converted_b

print("\n========== INTEGER ADDITION ==========")

print("Result:", result)
print("Data Type:", type(result))


# 5. ADD INTEGER AND FLOAT

final_result = result + c

print("\n========== FLOAT ADDITION ==========")

print("Final Result:", final_result)
print("Data Type:", type(final_result))


# 6. UNDERSTANDING THE RESULT

# result = 300 (int)
# c = 50.5 (float)
#
# When an integer and a float are added,
# Python automatically converts the integer
# into a float.
#
# Therefore:
# 300 + 50.5 = 350.5
# Final data type = float



