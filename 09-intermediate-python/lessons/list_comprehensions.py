# Create a list of numbers
numbers = [1, 2, 3, 4, 5, 6]

# Create a new list containing the squares
squares = [number * number for number in numbers]

print("Numbers:", numbers)
print("Squares:", squares)

# Create a list containing only even numbers
even_numbers = [number for number in numbers if number % 2 == 0]

print("Even Numbers:", even_numbers)

# Convert names to uppercase
names = ["rahim", "karim", "sara"]

uppercase_names = [name.upper() for name in names]

print("Uppercase Names:", uppercase_names)


# Explanation:
# 1. A list comprehension creates a new list from an existing collection.
# 2. The numbers list contains six integers.
# 3. The squares comprehension multiplies each number by itself.
# 4. The for loop inside the comprehension visits each number.
# 5. The even_numbers comprehension checks whether each number is even.
# 6. The modulo operator (%) gives the remainder after division.
# 7. A number is even when number % 2 equals zero.
# 8. The if condition filters which numbers are added to the new list.
# 9. upper() converts each name into uppercase letters.
# 10. List comprehensions can make simple list operations shorter.