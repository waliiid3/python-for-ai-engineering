rows = int(input("Enter the number of rows: "))

for i in range(1, rows + 1):

    for j in range(i):
        print("*", end="")

    print()


# STEP-BY-STEP EXPLANATION
#
# 1. We ask the user how many rows they want.
# 2. The outer for loop controls the number of rows.
# 3. The outer loop starts at 1 and ends at the number of rows.
# 4. The inner for loop prints stars in each row.
# 5. range(i) controls how many stars are printed.
# 6. end="" keeps the stars on the same line.
# 7. The final print() moves the cursor to the next line.
# 8. The outer loop then starts the next row.
# 9. This process continues until all rows are printed.