

# Basic if statement

age = 22

if age >= 18:
    print("You are an adult.")


#  if-else statement

user_age = 16

if user_age >= 18:
    print("You are an adult.")
else:
    print("You are a minor.")


# Grade  

score = 85

if score >= 90:
    print("Grade: A")
elif score >= 80:
    print("Grade: B")
elif score >= 70:
    print("Grade: C")
elif score >= 60:
    print("Grade: D")
else:
    print("Grade: F")


# User input

user_age = int(input("Enter your age: "))

if user_age >= 18:
    print("You are eligible to register.")
else:
    print("You are not eligible to register.")


# Independent if statements

temperature = 35

if temperature > 30:
    print("It is hot.")

if temperature > 20:
    print("Temperature is above 20 degrees.")

if temperature < 0:
    print("Freezing temperature.")
