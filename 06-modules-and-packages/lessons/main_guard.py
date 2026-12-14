def greet():
    print("Welcome to Python!")


def main():
    print("Program started.")

    greet()

    print("Program finished.")


if __name__ == "__main__":
    main()


# STEP-BY-STEP EXPLANATION
#
# 1. We create a function called greet().
# 2. We create another function called main().
# 3. main() calls greet().
# 4. __name__ is a special Python variable.
# 5. When we run this file directly, __name__ becomes "__main__".
# 6. The condition checks whether this file is running directly.
# 7. If it is running directly, main() is executed.
# 8. This helps prevent the main program from running automatically
#    when another file imports this module.