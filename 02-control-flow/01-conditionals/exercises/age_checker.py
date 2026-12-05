age = int(input("Enter your age: "))

if age < 0:
    print("Invalid age.")

elif age < 13:
    print("You are a child.")

elif age < 20:
    print("You are a teenager.")

elif age < 60:
    print("You are an adult.")

else:
    print("You are a senior citizen.")


# STEP-BY-STEP EXPLANATION
#
# 1. input() asks the user to enter their age.
# 2. int() converts the input into an integer.
# 3. The first if checks whether the age is negative.
# 4. If the age is less than 13, the person is a child.
# 5. If the age is less than 20, the person is a teenager.
# 6. If the age is less than 60, the person is an adult.
# 7. Otherwise, the person is a senior citizen.
# 8. Python executes only the first condition that is True.