def calculate_age(age):
    # Check whether the age is negative
    if age < 0:
        raise ValueError("Age cannot be negative.")

    print("Your age is:", age)


try:
    user_age = int(input("Enter your age: "))

    calculate_age(user_age)

except ValueError as error:
    print("Error:", error)