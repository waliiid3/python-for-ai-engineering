# Create a generator function
def generate_numbers(limit):
    for number in range(1, limit + 1):
        yield number


# Create a generator object
numbers = generate_numbers(10)

# Calculate the total
total = 0

# Process generated numbers one at a time
for number in numbers:
    print("Generated Number:", number)

    total = total + number

# Display the total
print("Total:", total)


# Explanation:
# 1. generate_numbers() is a generator function.
# 2. limit determines how many numbers the generator should produce.
# 3. range(1, limit + 1) generates numbers starting from one.
# 4. yield returns one number at a time.
# 5. Unlike a normal return statement, yield pauses the function.
# 6. When another number is requested, the generator continues.
# 7. numbers stores the generator object.
# 8. total = 0 initializes the variable used to calculate the sum.
# 9. The for loop retrieves each generated number.
# 10. total = total + number adds each number to the running total.
# 11. The program does not need to create a separate list of all numbers.
# 12. Generators are useful when processing large datasets.