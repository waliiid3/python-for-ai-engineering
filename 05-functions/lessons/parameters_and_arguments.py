# Function with one parameter.

def greet_user(name):
    print(f"Hello, {name}!")


greet_user("Walid")
greet_user("Ahmed")


# Function with multiple parameters.

def display_student(name, age, department):
    print("Name:", name)
    print("Age:", age)
    print("Department:", department)


display_student("Wakar", 23, "Computer Science")


# Function that receives numbers.

def calculate_area(length, width):
    area = length * width
    print("Area:", area)


calculate_area(10, 5)


# Function that receives a list.

def display_numbers(numbers):
    print("\nNumbers:")

    for number in numbers:
        print(number)


number_list = [10, 20, 30, 40, 50]

display_numbers(number_list)


# Function that receives a dictionary.

def display_employee(employee):
    print("\nEmployee Information:")
    print("Name:", employee["name"])
    print("Department:", employee["department"])


employee = {
    "name": "David",
    "department": "Engineering"
}

display_employee(employee)


# ==========================================
# STEP-BY-STEP EXPLANATION
# ==========================================

# STEP 1:
# A parameter is a variable written inside
# the parentheses of a function definition.

# STEP 2:
# An argument is the actual value passed
# when the function is called.

# STEP 3:
# In greet_user("Alice"), name is the parameter
# and "Alice" is the argument.

# STEP 4:
# A function can accept multiple parameters.
# Positional arguments are assigned from left to right.

# STEP 5:
# calculate_area receives length and width.
# It multiplies them to calculate the area.

# STEP 6:
# A list can be passed as one argument.
# The function can iterate through its elements.

# STEP 7:
# A dictionary can also be passed as one argument.
# Dictionary values are accessed using their keys.

# IMPORTANT:
# Parameters allow functions to work with different inputs.
