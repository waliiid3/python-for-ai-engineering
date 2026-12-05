correct_username = "admin"
correct_password = "12345"

username = input("Enter your username: ")
password = input("Enter your password: ")


if username == correct_username and password == correct_password:
    print("Login successful! Welcome, admin.")

elif username == correct_username:
    print("Incorrect password.")

elif password == correct_password:
    print("Incorrect username.")

else:
    print("Incorrect username and password.")


# STEP-BY-STEP EXPLANATION
#
# 1. We create two variables for the correct username and password.
# 2. We ask the user to enter their username.
# 3. We ask the user to enter their password.
# 4. The first if checks whether BOTH username and password are correct.
# 5. The and operator means both conditions must be True.
# 6. The first elif checks whether only the username is correct.
# 7. The second elif checks whether only the password is correct.
# 8. The else executes if both credentials are incorrect.
# 9. The program displays the appropriate login message.
#
# NOTE:
# This is only a learning example.
# Real applications should never store passwords as plain text.