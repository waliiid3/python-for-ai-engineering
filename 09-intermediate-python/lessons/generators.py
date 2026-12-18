# Create a generator function
def generate_numbers():
    yield 1
    yield 2
    yield 3
    yield 4
    yield 5


# Create a generator object
numbers = generate_numbers()

# Get values from the generator
for number in numbers:
    print(number)


# Create another generator
def generate_squares(limit):
    for number in range(1, limit + 1):
        yield number * number


# Display generated squares
for square in generate_squares(5):
    print("Square:", square)


# Explanation:
# 1. A generator is a function that produces values one at a time.
# 2. A generator function uses the yield keyword.
# 3. yield returns a value without ending the function permanently.
# 4. When the generator is requested again, it continues from where it stopped.
# 5. generate_numbers() creates a generator object.
# 6. The for loop requests values from the generator one at a time.
# 7. generate_squares() generates the square of each number.
# 8. range(1, limit + 1) generates numbers from 1 through limit.
# 9. The generator does not need to create a complete list of squares.
# 10. Generators can save memory when processing large amounts of data.