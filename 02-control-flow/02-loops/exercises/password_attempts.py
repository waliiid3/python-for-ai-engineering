correct_password = "secreTT#@_2173"

attempts = 0
max_attempts = 3

while attempts < max_attempts:

    password = input("Enter your password: ")

    if password == correct_password:
        print("Login successful!")
        break

    else:
        attempts = attempts + 1

        remaining = max_attempts - attempts

        if remaining > 0:
            print("Incorrect password.")
            print("Attempts remaining:", remaining)

        else:
            print("You have used all your attempts.")
            print("Access denied.")


# STEP-BY-STEP EXPLANATION
#
# 1. We store the correct password in correct_password.
# 2. attempts counts how many incorrect attempts have been made.
# 3. max_attempts stores the maximum number of attempts.
# 4. The while loop continues while attempts is less than 3.
# 5. The user enters a password.
# 6. The if statement checks whether the password is correct.
# 7. If it is correct, break immediately stops the loop.
# 8. Otherwise, attempts increases by 1.
# 9. remaining calculates how many attempts are left.
# 10. If attempts remain, the program asks the user to try again.
# 11. If no attempts remain, access is denied.