try:
    # Ask the user for a number
    number = int(input("Enter a number: "))

    # Divide the number by 2
    result = 100 / number

    print("Result:", result)

except:
    # This runs when an error occurs
    print("Something went wrong!")

print("Program finished.")