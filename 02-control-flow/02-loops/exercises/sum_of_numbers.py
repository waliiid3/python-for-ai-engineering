number = int(input("Enter a positive number: "))

total = 0

for i in range(1, number + 1):

    total = total + i

print("Sum:", total)


# STEP-BY-STEP EXPLANATION
#
# 1. We ask the user to enter a positive number.
# 2. total starts at 0.
# 3. The for loop starts from 1.
# 4. The loop continues up to the user's number.
# 5. Each time the loop runs, i gets the next number.
# 6. total = total + i adds the current number to total.
# 7. After the loop finishes, total contains the final sum.
# 8. print() displays the result.