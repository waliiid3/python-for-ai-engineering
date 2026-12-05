secret_number = 7

guess = 0

while guess != secret_number:

    guess = int(input("Guess the number between 1 and 10: "))

    if guess < secret_number:
        print("Too low! Try again.")

    elif guess > secret_number:
        print("Too high! Try again.")

    else:
        print("Congratulations! You guessed the correct number.")


# STEP-BY-STEP EXPLANATION
#
# 1. We store the secret number in secret_number.
# 2. We set guess to 0 before starting the loop.
# 3. The while loop continues while guess is not equal to secret_number.
# 4. The user enters a number.
# 5. If the guess is smaller than the secret number, we print Too low.
# 6. If the guess is larger, we print Too high.
# 7. Otherwise, the guess is correct.
# 8. When guess becomes equal to secret_number, the while condition becomes False.
# 9. The loop stops automatically.