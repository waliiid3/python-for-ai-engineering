try:
    # Get two numbers from the user
    first_number = int(input("Enter the first number: "))
    second_number = int(input("Enter the second number: "))

    # Divide the numbers
    result = first_number / second_number

    print("Result:", result)

except ValueError:
    print("Please enter valid numbers.")

except ZeroDivisionError:
    print("You cannot divide by zero.")

print("Program finished.")