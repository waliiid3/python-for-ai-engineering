
"""
====================================================
            FINANCIAL CALCULATIONS
====================================================

Objective:
Build a simple financial calculation program
using variables and numeric data types.

Topics Covered:
- input()
- float()
- int()
- Arithmetic Operations
- Variables
- Formulas

====================================================
"""


print("========== FINANCIAL INFORMATION ==========")

initial_balance = float(input("Enter initial balance: "))
monthly_income = float(input("Enter monthly income: "))
monthly_expenses = float(input("Enter monthly expenses: "))
number_of_months = int(input("Enter number of months: "))



total_income = monthly_income * number_of_months

total_expenses = monthly_expenses * number_of_months

final_balance = initial_balance + total_income - total_expenses




print("\n========== FINANCIAL SUMMARY ==========")

print("Initial Balance:", initial_balance)
print("Total Income:", total_income)
print("Total Expenses:", total_expenses)
print("Final Account Balance:", final_balance)




print("\n========== DATA TYPE INFORMATION ==========")

print("Initial Balance:", type(initial_balance))
print("Monthly Income:", type(monthly_income))
print("Monthly Expenses:", type(monthly_expenses))
print("Number of Months:", type(number_of_months))
print("Final Balance:", type(final_balance))



