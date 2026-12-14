import random

secret_number = random.randint(1, 10)

guess = 0

print("GUESS THE NUMBER")
print("I selected a number between 1 and 10.")

while guess != secret_number:

    guess = int(input("Enter your guess: "))

    if guess < secret_number:
        print("Too low! Try again.")

    elif guess > secret_number:
        print("Too high! Try again.")

    else:
        print("Congratulations! You guessed correctly.")


# STEP-BY-STEP EXPLANATION
#
# 1. We import the random module.
# 2. randint(1, 10) generates a random number between 1 and 10.
# 3. We store that number in secret_number.
# 4. guess starts at 0.
# 5. The while loop continues while the guess is incorrect.
# 6. The user enters a number.
# 7. If the guess is smaller, we print Too low.
# 8. If the guess is larger, we print Too high.
# 9. Otherwise, the user guessed correctly.
# 10. The loop stops when guess equals secret_number.