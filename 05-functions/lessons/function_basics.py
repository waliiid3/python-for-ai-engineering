# Define a simple function.

def greet():
    print("Hello! Welcome to Python Functions.")


# Call the function.
greet()


# A function can be called multiple times.

greet()
greet()


# Function with a docstring.

def show_welcome_message():
    """Display a welcome message."""
    print("Welcome to Python for AI Engineering!")


show_welcome_message()


# Function that displays user information.

def display_profile():
    name = "Walid"
    role = "AI Engineer"

    print("Name:", name)
    print("Role:", role)


display_profile()


# Function that performs a calculation.

def calculate_square():
    number = 5
    square = number ** 2

    print("Number:", number)
    print("Square:", square)


calculate_square()


# ==========================================
# STEP-BY-STEP EXPLANATION
# ==========================================

# STEP 1:
# def is the keyword used to define a function.

# STEP 2:
# greet is the function name.
# Parentheses are used to hold parameters if needed.

# STEP 3:
# Indented statements belong to the function body.

# STEP 4:
# Defining a function does not execute its code.
# The function must be called using its name and parentheses.

# STEP 5:
# greet() executes the statements inside the function.

# STEP 6:
# A function can be called multiple times.
# This prevents us from writing the same code repeatedly.

# STEP 7:
# A docstring describes what a function does.
# It is written inside triple quotation marks.

# STEP 8:
# Variables created inside a function are local variables.

# STEP 9:
# The calculate_square function uses ** as the exponent operator.
# 5 ** 2 means 5 multiplied by itself.

# IMPORTANT:
# Functions help organize code into reusable blocks.
