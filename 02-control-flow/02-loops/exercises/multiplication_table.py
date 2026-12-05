number = int(input("Enter a number: "))

print("Multiplication Table of", number)

for i in range(1, 11):
    result = number * i

    print(number, "x", i, "=", result)


# STEP-BY-STEP EXPLANATION
#
# 1. We ask the user to enter a number.
# 2. int() converts the input into an integer.
# 3. The for loop starts from 1 and ends at 10.
# 4. range(1, 11) generates numbers from 1 to 10.
# 5. Each time the loop runs, i gets the next number.
# 6. We multiply the user's number by i.
# 7. The result is stored in the result variable.
# 8. print() displays each multiplication result.
# 9. The loop stops after completing 10 iterations.