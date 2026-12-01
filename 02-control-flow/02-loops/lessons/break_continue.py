# break

print("BREAK EXAMPLE:")

for number in range(1, 11):

    if number == 5:
        break

    print(number)


# continue

print("\nCONTINUE EXAMPLE:")

for number in range(1, 11):

    if number == 5:
        continue

    print(number)


# Find a specific number

numbers = [10, 20, 30, 40, 50]

for number in numbers:

    if number == 30:
        print("\nNumber found:", number)
        break


# Skip odd numbers

print("\nEven numbers:")

for number in range(1, 11):

    if number % 2 != 0:
        continue

    print(number)


# Break inside a while loop

count = 1

while True:

    if count > 5:
        break

    print("Count:", count)
    count += 1

print("Loop stopped.")
