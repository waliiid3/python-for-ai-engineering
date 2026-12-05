# *args collects positional arguments into a tuple.

def calculate_sum(*args):
    print("Received Values:", args)
    return sum(args)


result = calculate_sum(10, 20, 30, 40)

print("Sum:", result)


# Another example using *args.

def display_names(*names):
    print("\nNames:")

    for name in names:
        print(name)


display_names("Alice", "Bob", "Charlie")


# **kwargs collects keyword arguments into a dictionary.

def display_profile(**kwargs):
    print("\nProfile:", kwargs)

    for key, value in kwargs.items():
        print(f"{key}: {value}")


display_profile(
    name="Walid",
    role="AI Engineer",
    country="Bangladesh"
)


# Combining normal parameters, *args, and **kwargs.

def show_information(title, *args, **kwargs):
    print("\nTitle:", title)
    print("Additional Values:", args)
    print("Extra Details:", kwargs)


show_information(
    "User Information",
    "Python",
    "Java",
    experience=2,
    active=True
)


# ==========================================
# STEP-BY-STEP EXPLANATION
# ==========================================

# STEP 1:
# *args allows a function to receive
# a variable number of positional arguments.

# STEP 2:
# Python collects those arguments into a tuple.

# STEP 3:
# sum(args) adds all the received numbers.

# STEP 4:
# **kwargs allows a function to receive
# a variable number of keyword arguments.

# STEP 5:
# Python collects keyword arguments into a dictionary.

# STEP 6:
# kwargs.items() provides each dictionary key and value.

# STEP 7:
# A function can combine normal parameters,
# *args, and **kwargs.

# IMPORTANT:
# args and kwargs are conventional names.
# The special behavior comes from * and **.
