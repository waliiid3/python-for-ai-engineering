# Basic nested conditional

age = 22
has_identity_card = True

if age >= 18:
    print("Age requirement satisfied.")

    if has_identity_card:
        print("Identity verified.")
        print("Access granted.")
    else:
        print("Please provide your identity card.")

else:
    print("Access denied.")


# AI system access

user_role = "developer"
account_active = True

if account_active:

    if user_role == "admin":
        print("\nFull system access.")

    elif user_role == "developer":
        print("\nDeveloper access granted.")

    else:
        print("\nLimited access.")

else:
    print("\nAccount is inactive.")


# Nested conditions with multiple requirements

age = 25
has_degree = True
has_experience = True

if age >= 18:

    if has_degree:

        if has_experience:
            print("\nEligible for the position.")
        else:
            print("\nMore experience required.")

    else:
        print("\nDegree requirement not satisfied.")

else:
    print("\nMinimum age requirement not satisfied.")
