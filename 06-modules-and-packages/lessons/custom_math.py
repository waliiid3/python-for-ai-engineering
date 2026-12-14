def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        return "Cannot divide by zero."

    return a / b


# STEP-BY-STEP EXPLANATION
#
# 1. This file is our own Python module.
# 2. We create four mathematical functions.
# 3. add() adds two numbers.
# 4. subtract() subtracts the second number from the first.
# 5. multiply() multiplies two numbers.
# 6. divide() divides the first number by the second.
# 7. The if statement prevents division by zero.
# 8. Other Python files can import these functions.