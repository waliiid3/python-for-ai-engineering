
employees = {
    "EMP101": {
        "name": "Alice",
        "department": "Engineering",
        "salary": 65000
    },
    "EMP102": {
        "name": "Bob",
        "department": "Data Science",
        "salary": 70000
    },
    "EMP103": {
        "name": "Charlie",
        "department": "Engineering",
        "salary": 60000
    }
}

print("========== EMPLOYEE DIRECTORY ==========")

for employee_id, details in employees.items():
    print(f"\nEmployee ID: {employee_id}")
    print(f"Name: {details['name']}")
    print(f"Department: {details['department']}")
    print(f"Salary: {details['salary']}")

search_id = input("\nEnter employee ID to search: ").upper()

if search_id in employees:
    print("\nEmployee Found:")
    print(employees[search_id])
else:
    print("Employee not found.")

new_id = input("\nEnter new employee ID: ").upper()

if new_id in employees:
    print("That employee ID already exists.")
else:
    new_name = input("Name: ")
    new_department = input("Department: ")
    new_salary = float(input("Salary: "))

    if new_salary < 0:
        print("Salary cannot be negative.")
    else:
        employees[new_id] = {
            "name": new_name,
            "department": new_department,
            "salary": new_salary
        }

        print("Employee added successfully.")

print("\nTotal Employees:", len(employees))


"""
==========================================
STEP-BY-STEP EXPLANATION
==========================================

STEP 1:
employees is a dictionary containing employee records.

Each employee ID is a key in the outer dictionary.


STEP 2:
Each employee ID points to another dictionary.

That inner dictionary stores the employee's name,
department, and salary.

This structure is called a nested dictionary.


STEP 3:
items() returns each employee ID and its details.

The for loop iterates through all employee records.


STEP 4:
details["name"] retrieves the employee's name.

details["department"] retrieves the department.

details["salary"] retrieves the salary.


STEP 5:
input() asks the user for an employee ID.

upper() converts the entered ID into uppercase.

This makes lowercase input match uppercase IDs.


STEP 6:
if search_id in employees checks whether
the entered employee ID exists as a dictionary key.


STEP 7:
If the key exists, employees[search_id]
retrieves that employee's complete inner dictionary.

Otherwise, the program displays "Employee not found."


STEP 8:
The program asks for a new employee ID.

It checks whether that ID already exists.

This prevents an existing employee record
from being accidentally overwritten.


STEP 9:
If the ID is new, the program collects
the employee's name, department, and salary.


STEP 10:
The salary is checked to make sure it is not negative.

A negative salary is rejected.


STEP 11:
If the salary is valid, a new dictionary is created
and assigned to employees[new_id].

This adds a new employee record to the outer dictionary.


STEP 12:
len(employees) counts how many employee IDs
currently exist in the directory.


IMPORTANT CONCEPT:
Nested dictionaries are useful when each record
contains multiple related attributes.

This structure is common in configuration data,
API responses, and application records.
"""
