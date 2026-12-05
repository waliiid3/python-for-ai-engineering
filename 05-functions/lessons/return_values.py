# Function that returns a value.

def add_numbers(first, second):
    result = first + second
    return result


total = add_numbers(10, 20)

print("Addition:", total)


# Function that returns multiplication.

def multiply_numbers(first, second):
    return first * second


result = multiply_numbers(5, 4)

print("Multiplication:", result)


# Returning multiple values.

def calculate_statistics(numbers):
    total = sum(numbers)
    count = len(numbers)
    average = total / count

    return total, count, average


scores = [80, 90, 75, 95]

total, count, average = calculate_statistics(scores)

print("\nTotal:", total)
print("Count:", count)
print("Average:", average)


# Returning a dictionary.

def create_user(name, age):
    return {
        "name": name,
        "age": age,
        "active": True
    }


user = create_user("Alice", 22)

print("\nUser:", user)


# Returning a list.

def get_even_numbers(numbers):
    return [
        number for number in numbers
        if number % 2 == 0
    ]


values = [1, 2, 3, 4, 5, 6]

even_numbers = get_even_numbers(values)

print("\nEven Numbers:", even_numbers)


# ==========================================
# STEP-BY-STEP EXPLANATION
# ==========================================

# STEP 1:
# return sends a value from a function
# back to the place where the function was called.

# STEP 2:
# add_numbers receives two values.
# It adds them and returns the result.

# STEP 3:
# The returned value is stored in the total variable.

# STEP 4:
# print() displays information in the terminal.
# return provides a value that other code can reuse.

# STEP 5:
# Python can return multiple values.
# In this example, the function returns a tuple.

# STEP 6:
# Tuple unpacking assigns the returned values
# to total, count, and average.

# STEP 7:
# A function can return a dictionary
# containing several related values.

# STEP 8:
# A function can also return a list.
# List comprehension selects only even numbers.

# IMPORTANT:
# return ends the function execution.
# Code after return in the same execution path
# will not execute.
