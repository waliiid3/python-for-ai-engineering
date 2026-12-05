"""
What is a Lambda Function in Python?
------------------------------------
A lambda function is a small, anonymous (unnamed) function defined in a single line.
- Syntax: lambda arguments: expression
- Characteristics: 
  1. Can take any number of arguments, separated by commas.
  2. Can only contain a single expression (no multi-line blocks or statements).
  3. Automatically returns the result of the expression without using the `return` keyword.
- Best Practice: Use lambdas for short, throwaway operations passed as arguments to 
  higher-order functions like `map()`, `filter()`, and `sorted()`. Use a standard `def` 
  function if you need to reuse the function or write complex logic.
"""



# Lambda function.

square = lambda number: number ** 2

print("Square:", square(5))


# Lambda with multiple parameters.

add = lambda first, second: first + second

print("Addition:", add(10, 20))


# Lambda with sorted().

students = [
    {"name": "Alice", "score": 85},
    {"name": "Bob", "score": 92},
    {"name": "Charlie", "score": 78}
]

sorted_students = sorted(
    students,
    key=lambda student: student["score"]
)

print("\nStudents Sorted by Score:")

for student in sorted_students:
    print(student)


# Recursive function: countdown.

def countdown(number):

    if number == 0:
        print("Finished!")
        return

    print(number)

    countdown(number - 1)


print("\nCountdown:")

countdown(5)


# Recursive factorial calculation.

def factorial(number):

    if number < 0:
        raise ValueError("Factorial is not defined for negative numbers.")

    if number <= 1:
        return 1

    return number * factorial(number - 1)


print("\nFactorial of 5:", factorial(5))


# ==========================================
# STEP-BY-STEP EXPLANATION
# ==========================================

# STEP 1:
# A lambda function creates a small anonymous function.
# It can contain a single expression.

# STEP 2:
# lambda number: number ** 2 receives a number
# and returns its square.

# STEP 3:
# sorted() accepts a key function.
# The lambda tells sorted() to compare students
# using their score.

# STEP 4:
# Recursion occurs when a function calls itself.

# STEP 5:
# Every recursive function needs a base case.
# The base case prevents endless recursive calls.

# STEP 6:
# countdown() prints the current number
# and calls itself with a smaller number.

# STEP 7:
# factorial() multiplies the current number
# by the factorial of the previous number.

# STEP 8:
# factorial(5) calculates:
# 5 * 4 * 3 * 2 * 1 = 120.

# STEP 9:
# Negative factorial inputs are rejected
# because factorial is not defined for them.

# IMPORTANT:
# Recursion needs a reachable base case.
# Otherwise, Python can raise RecursionError.
