
# Basic while loop

count = 1

while count <= 5:
    print(count)
    count += 1


# Countdown

countdown = 5

while countdown > 0:
    print(countdown)
    countdown -= 1

print("Finished!")


# User input

user_input = ""

while user_input != "exit":
    user_input = input("Enter a command (type exit to stop): ")

    if user_input != "exit":
        print("You entered:", user_input)

print("Program terminated.")


# Accumulate numbers

number = 1
total = 0

while number <= 10:
    total += number
    number += 1

print("\nSum:", total)


# Process until a condition is met

balance = 1000
withdrawal = 200

while balance >= withdrawal:
    balance -= withdrawal
    print("Remaining balance:", balance)

print("Insufficient balance for another withdrawal.")
