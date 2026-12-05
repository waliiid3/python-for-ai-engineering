def add(first, second):
    return first + second


def subtract(first, second):
    return first - second


def multiply(first, second):
    return first * second


def divide(first, second):
    if second == 0:
        return None

    return first / second


def calculator():
    print("========== CALCULATOR ==========")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")

    choice = input("Choose an operation: ")

    first = float(input("Enter first number: "))
    second = float(input("Enter second number: "))

    if choice == "1":
        result = add(first, second)

    elif choice == "2":
        result = subtract(first, second)

    elif choice == "3":
        result = multiply(first, second)

    elif choice == "4":
        result = divide(first, second)

        if result is None:
            print("Cannot divide by zero.")
            return

    else:
        print("Invalid operation.")
        return

    print("Result:", result)


calculator()


# ==========================================
# STEP-BY-STEP EXPLANATION
# ==========================================

# STEP 1:
# Four functions handle four mathematical operations.

# STEP 2:
# Each function receives two numbers as parameters.

# STEP 3:
# Each function returns its calculated result.

# STEP 4:
# divide() checks whether the second number is zero.
# Division by zero is not allowed.

# STEP 5:
# calculator() displays the available operations.

# STEP 6:
# The user selects an operation and enters two numbers.

# STEP 7:
# Conditional statements determine which function to call.

# STEP 8:
# The selected function calculates and returns the result.

# STEP 9:
# If division returns None, the program displays
# an error message and exits the calculator function.

# STEP 10:
# calculator() is called at the end to start the program.

# IMPORTANT:
# Each mathematical operation is separated into its own function.
