# Basic nested loops

for row in range(1, 4):

    for column in range(1, 4):
        print("Row:", row, "Column:", column)


#  Multiplication pattern

print("\nMultiplication pattern:")

for number in range(1, 4):

    for multiplier in range(1, 4):
        print(number * multiplier, end=" ")

    print()


#  Right triangle star pattern

print("\nStar pattern:")

for row in range(1, 6):

    for column in range(row):
        print("*", end=" ")

    print()


# Reverse star pattern

print("\nReverse star pattern:")

for row in range(5, 0, -1):

    for column in range(row):
        print("*", end=" ")

    print()


# Nested loops with conditions

print("\nGrid pattern:")

for row in range(1, 4):

    for column in range(1, 4):

        if row == column:
            print("X", end=" ")
        else:
            print("O", end=" ")

    print()
