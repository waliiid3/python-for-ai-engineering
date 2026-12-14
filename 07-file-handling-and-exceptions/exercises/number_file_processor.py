try:
    # Ask how many numbers the user wants to enter
    count = int(input("How many numbers do you want to enter? "))

    # Open the file in write mode
    with open("07-file-handling-and-exceptions/numbers.txt", "w") as file:

        # Repeat the input process based on the user's choice
        for i in range(count):
            number = float(input("Enter a number: "))

            # Convert the number to a string and save it in the file
            # Add a new line after each number
            file.write(str(number) + "\n")

    print("\nNumbers saved successfully!")

    # Open the file in read mode
    with open("07-file-handling-and-exceptions/numbers.txt", "r") as file:
        # Read all lines and store them in a list
        lines = file.readlines()

    # Initialize the total
    total = 0

    # Process each line from the file
    for line in lines:
        # Convert the text into a decimal number
        number = float(line)

        # Add the number to the running total
        total = total + number

    # Display the numbers and their total
    print("Numbers:", lines)
    print("Total:", total)

except ValueError:
    # Handle invalid number input
    print("Error: Please enter valid numbers.")


# Explanation:
# 1. try allows Python to execute code that might produce an error.
# 2. input() asks the user how many numbers they want to enter.
# 3. int() converts the user's input into an integer.
# 4. open() opens the numbers.txt file.
# 5. "w" means write mode. It creates the file if it does not exist
#    and replaces its previous content if it already exists.
# 6. with automatically closes the file after the indented block finishes.
# 7. range(count) repeats the loop based on the number entered by the user.
# 8. float() converts each entered value into a decimal number.
# 9. str() converts the number into text because files store text.
# 10. "\n" moves the next number to a new line in the file.
# 11. "r" opens the file in read mode.
# 12. readlines() reads all lines and stores them in a list.
# 13. total = 0 creates a variable to store the sum of the numbers.
# 14. The for loop processes each line from the file.
# 15. float(line) converts each line from text into a decimal number.
# 16. total = total + number adds each number to the running total.
# 17. print() displays the saved numbers and their total.
# 18. except ValueError handles invalid input, such as entering
#     letters instead of numbers.