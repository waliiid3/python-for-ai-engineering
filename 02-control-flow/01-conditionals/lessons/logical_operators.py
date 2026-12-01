# AND: All conditions must be True

age = 22
has_ticket = True

print("AND Example:", age >= 18 and has_ticket)


# OR: At least one condition must be True

is_admin = False
is_moderator = True

print("OR Example:", is_admin or is_moderator)


# NOT: Reverses a Boolean value

is_banned = False

print("NOT Example:", not is_banned)


# Practical example: Login system

username = "walid"
password_correct = True
account_active = True

if username == "walid" and password_correct and account_active:
    print("\nLogin successful.")
else:
    print("\nLogin failed.")


# Practical example: Access control

user_age = 17
has_parental_permission = True

if user_age >= 18 or has_parental_permission:
    print("Access allowed.")
else:
    print("Access denied.")


# Combining multiple logical operators

is_verified = True
is_suspended = False
has_subscription = True

if is_verified and not is_suspended and has_subscription:
    print("Premium features unlocked.")
else:
    print("Premium features unavailable.")
