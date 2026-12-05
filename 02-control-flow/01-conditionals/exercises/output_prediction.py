# QUESTION 1

x = 10

if x > 5:
    print("A")

if x > 8:
    print("B")

else:
    print("C")


# QUESTION 2

age = 20
has_license = True

if age >= 18 and has_license:
    print("You can drive.")

else:
    print("You cannot drive.")


# QUESTION 3

score = 85

if score >= 90:
    print("Excellent")

elif score >= 80:
    print("Very Good")

elif score >= 70:
    print("Good")

else:
    print("Needs Improvement")


# QUESTION 4

temperature = 30

if temperature > 35:
    print("Very Hot")

elif temperature > 25:
    print("Hot")

elif temperature > 15:
    print("Warm")

else:
    print("Cold")


# QUESTION 5

username = "admin"
password = "12345"

if username == "admin":

    if password == "admin123":
        print("Login successful.")

    else:
        print("Incorrect password.")

else:
    print("Incorrect username.")


# STEP-BY-STEP EXPLANATION
#
# QUESTION 1:
# 1. x is 10.
# 2. 10 > 5 is True, so A is printed.
# 3. 10 > 8 is also True, so B is printed.
# 4. C is not printed because the second if condition is True.
#
# QUESTION 2:
# 1. age is 20.
# 2. has_license is True.
# 3. age >= 18 is True.
# 4. Both conditions connected by and are True.
# 5. Therefore, "You can drive." is printed.
#
# QUESTION 3:
# 1. score is 85.
# 2. score >= 90 is False.
# 3. score >= 80 is True.
# 4. Therefore, "Very Good" is printed.
# 5. Python skips the remaining conditions.
#
# QUESTION 4:
# 1. temperature is 30.
# 2. temperature > 35 is False.
# 3. temperature > 25 is True.
# 4. Therefore, "Hot" is printed.
#
# QUESTION 5:
# 1. The username is admin.
# 2. The first if condition is True.
# 3. Python enters the nested if statement.
# 4. The password is 12345, not admin123.
# 5. Therefore, "Incorrect password." is printed.