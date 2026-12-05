# Global variable.

application_name = "Python Learning System"


def display_application():
    print("Application:", application_name)


display_application()


# Local variables.

def calculate_square():
    number = 5
    square = number ** 2

    print("Number:", number)
    print("Square:", square)


calculate_square()


# A local variable cannot normally be accessed
# directly outside its function.

# print(number)  # This would raise a NameError.


# Modifying a global variable.

counter = 0


def increase_counter():
    global counter
    counter += 1


increase_counter()
increase_counter()
increase_counter()

print("\nCounter:", counter)


# Local variable with the same name as a global variable.

message = "Original Message"


def change_message():
    message = "Updated Local Message"
    print("Inside Function:", message)


change_message()

print("Outside Function:", message)


# ==========================================
# STEP-BY-STEP EXPLANATION
# ==========================================

# STEP 1:
# A global variable is defined outside functions.

# STEP 2:
# display_application can read application_name
# because it is a global variable.

# STEP 3:
# number and square are created inside calculate_square.
# They are local variables.

# STEP 4:
# Local variables normally cannot be accessed
# directly outside the function where they were created.

# STEP 5:
# global counter tells Python that counter refers
# to the variable defined outside the function.

# STEP 6:
# counter += 1 increases the global counter by one.

# STEP 7:
# change_message creates a local variable named message.
# It does not change the global message variable.

# IMPORTANT:
# Prefer passing values through parameters
# and returning results instead of frequently
# modifying global variables.
