start = int(input("Enter the starting number: "))
end = int(input("Enter the ending number: "))

even_count = 0
odd_count = 0

for number in range(start, end + 1):

    if number % 2 == 0:
        even_count = even_count + 1

    else:
        odd_count = odd_count + 1

print("Even numbers:", even_count)
print("Odd numbers:", odd_count)


# STEP-BY-STEP EXPLANATION
#
# 1. We ask the user to enter a starting number.
# 2. We ask the user to enter an ending number.
# 3. even_count stores how many even numbers we find.
# 4. odd_count stores how many odd numbers we find.
# 5. The for loop goes through every number in the given range.
# 6. number % 2 checks the remainder after dividing by 2.
# 7. If the remainder is 0, the number is even.
# 8. Otherwise, the number is odd.
# 9. We increase the appropriate counter by 1.
# 10. Finally, we print both totals.