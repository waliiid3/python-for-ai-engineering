def calculate_bonus(salary, bonus_percentage):
    return salary * (bonus_percentage / 100)


def calculate_total_salary(salary, bonus):
    return salary + bonus


def create_employee(name, department, salary, bonus_percentage):
    bonus = calculate_bonus(salary, bonus_percentage)

    total_salary = calculate_total_salary(salary, bonus)

    return {
        "name": name,
        "department": department,
        "base_salary": salary,
        "bonus": round(bonus, 2),
        "total_salary": round(total_salary, 2)
    }


def display_employee(employee):
    print("\n========== EMPLOYEE SALARY REPORT ==========")
    print("Name:", employee["name"])
    print("Department:", employee["department"])
    print("Base Salary:", employee["base_salary"])
    print("Bonus:", employee["bonus"])
    print("Total Salary:", employee["total_salary"])


def main():
    name = input("Employee name: ")
    department = input("Department: ")

    salary = float(input("Base salary: "))
    bonus_percentage = float(input("Bonus percentage: "))

    if salary < 0 or bonus_percentage < 0:
        print("Salary and bonus percentage cannot be negative.")
        return

    employee = create_employee(
        name,
        department,
        salary,
        bonus_percentage
    )

    display_employee(employee)


main()


# ==========================================
# STEP-BY-STEP EXPLANATION
# ==========================================

# STEP 1:
# calculate_bonus() calculates the bonus amount
# using the salary and bonus percentage.

# STEP 2:
# calculate_total_salary() adds the bonus
# to the base salary.

# STEP 3:
# create_employee() calls both calculation functions.

# STEP 4:
# It creates a dictionary containing the employee's
# salary information.

# STEP 5:
# display_employee() receives the dictionary
# and displays the salary report.

# STEP 6:
# main() collects the employee's information.

# STEP 7:
# The program checks that salary and bonus percentage
# are not negative.

# STEP 8:
# create_employee() generates the employee record.

# STEP 9:
# display_employee() displays the final report.

# IMPORTANT:
# This example does not calculate taxes or deductions.
