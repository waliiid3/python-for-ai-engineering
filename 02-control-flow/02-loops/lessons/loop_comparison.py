# FOR LOOP
# Useful when iterating over an iterable.

print("FOR LOOP:")

for number in range(1, 6):
    print(number)


# WHILE LOOP
# Useful when repetition depends on a condition.

print("\nWHILE LOOP:")

count = 1

while count <= 5:
    print(count)
    count += 1


# Same list using a for loop

numbers = [10, 20, 30, 40, 50]

print("\nUSING FOR LOOP:")

for number in numbers:
    print(number)


# Same list using a while loop

print("\nUSING WHILE LOOP:")

index = 0

while index < len(numbers):
    print(numbers[index])
    index += 1


#  Searching for a number using a for loop

target = 30

for number in numbers:

    if number == target:
        print("\nTarget found:", number)
        break
