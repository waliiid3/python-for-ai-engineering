try:
    # Get two numbers
    first_number = float(input("Enter first number: "))
    second_number = float(input("Enter second number: "))

    # Select an operation
    operation = input("Enter operation (+, -, *, /): ")

    # Perform the selected operation
    if operation == "+":
        result = first_number + second_number

    elif operation == "-":
        result = first_number - second_number

    elif operation == "*":
        result = first_number * second_number

    elif operation == "/":
        result = first_number / second_number

    else:
        print("Invalid operation.")
        result = None

    # Display the result
    if result is not None:
        print("Result:", result)

except ValueError:
    print("Error: Please enter valid numbers.")

except ZeroDivisionError:
    print("Error: Cannot divide by zero.")

# Explanation:
# 1. float() converts user input into decimal numbers.
# 2. We ask the user which mathematical operation to perform.
# 3. if and elif select the correct calculation.
# 4. result stores the calculated answer.
# 5. None means that no valid calculation was performed.
# 6. ValueError handles input that cannot be converted to a number.
# 7. ZeroDivisionError handles division by zero.