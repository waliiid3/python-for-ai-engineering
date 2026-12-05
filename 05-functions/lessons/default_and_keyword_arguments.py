# Default argument.

def greet(name="Guest"):
    print(f"Hello, {name}!")


greet()
greet("Alice")


# Multiple default arguments.

def create_profile(name, role="Developer", country="Bangladesh"):
    print("\nName:", name)
    print("Role:", role)
    print("Country:", country)


create_profile("Walid")
create_profile("Alice", "Data Scientist")
create_profile("Bob", country="Canada")


# Keyword arguments.

def calculate_total(price, quantity, discount):
    total = price * quantity
    final_total = total - discount

    return final_total


result = calculate_total(
    price=1000,
    quantity=3,
    discount=200
)

print("\nFinal Total:", result)


# Combining positional and keyword arguments.

def student_details(name, age, department):
    print("\nStudent Information:")
    print("Name:", name)
    print("Age:", age)
    print("Department:", department)


student_details("David", age=23, department="AI")


# ==========================================
# STEP-BY-STEP EXPLANATION
# ==========================================

# STEP 1:
# name="Guest" defines a default parameter value.
# If no argument is supplied, Python uses "Guest".

# STEP 2:
# Passing greet("Alice") overrides the default value.

# STEP 3:
# A function can have multiple default parameters.
# Parameters without defaults must appear before
# parameters with defaults.

# STEP 4:
# Keyword arguments use parameter names
# to identify which value should be assigned.

# STEP 5:
# calculate_total receives its arguments by keyword.
# This makes the function call easier to understand.

# STEP 6:
# Positional arguments can be followed by keyword arguments.
# Positional arguments must come first in this example.

# IMPORTANT:
# Default and keyword arguments make functions
# easier to reuse and call.
