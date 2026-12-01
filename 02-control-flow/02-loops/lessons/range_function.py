

# range(stop)

for number in range(5):
    print(number)


# range(start, stop)

print("\nStarting from 1:")

for number in range(1, 6):
    print(number)


# range(start, stop, step)

print("\nEven numbers:")

for number in range(2, 11, 2):
    print(number)


# Counting backwards

print("\nCountdown:")

for number in range(5, 0, -1):
    print(number)

print("Go!")


# Multiplication table here we are passing 1,11 cause in range function it doesm't not inculde the last index so we have to do it like n+1

number = 5

for multiplier in range(1, 11):
    result = number * multiplier
    print(number, "x", multiplier, "=", result)


# Sum of numbers using range()

total = 0

for number in range(1, 101):
    total += number

print("\nSum from 1 to 100:", total)
