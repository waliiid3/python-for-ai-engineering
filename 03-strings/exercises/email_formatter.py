email = input("Enter your email address: ")

# Remove surrounding whitespace and normalize case
formatted_email = email.strip().lower()

# Basic email validation
if "@" in formatted_email:

    username, separator, domain = formatted_email.partition("@")

    if (
        username
        and domain
        and "." in domain
        and not domain.startswith(".")
        and not domain.endswith(".")
        and " " not in formatted_email
    ):
        print("\nEmail formatting successful.")
        print("Original Email:", email)
        print("Formatted Email:", formatted_email)
        print("Username:", username)
        print("Domain:", domain)

    else:
        print("Invalid email format.")

else:
    print("Invalid email format: missing @ symbol.")


"""
This program takes an email address from the user,
removes unnecessary whitespace, converts it into
lowercase, and checks whether it has a basic
valid email format.

If the email format is valid, the program displays
the formatted email, username, and domain.

1. email = input("Enter your email address: ")

   - The input() function asks the user to enter
     an email address.
   - The entered email is stored in the variable email.

   Example:
       JohnDoe@GMAIL.COM

2. formatted_email = email.strip().lower()

   - strip() removes unnecessary whitespace from
     the beginning and end of the email address.
   - lower() converts all uppercase letters into
     lowercase letters.
   - The formatted result is stored in formatted_email.

   Example:
       Original:   " JohnDoe@GMAIL.COM "
       Formatted:  "johndoe@gmail.com"

3. if "@" in formatted_email:

   - Checks whether the email address contains
     the @ symbol.
   - The in operator checks whether a character
     or value exists inside a string.
   - If @ exists, the program continues.
   - Otherwise, the else block executes.

4. username, separator, domain =
   formatted_email.partition("@")

   - The partition() method splits a string into
     three parts using the specified separator.
   - Here, the @ symbol is used as the separator.

   It creates three variables:

       username  = Text before @
       separator = The @ symbol
       domain    = Text after @

   Example:
       Email: john@gmail.com

       username  = "john"
       separator = "@"
       domain    = "gmail.com"

5. if (username and domain and ...):

   This is a condition that checks several
   requirements for a basic email format.

   a) username

      - Checks whether the username is not empty.
      - An email cannot have an empty username.

   b) domain

      - Checks whether the domain is not empty.
      - An email must contain a domain.

   c) "." in domain

      - Checks whether the domain contains a dot.
      - Example: gmail.com

   d) not domain.startswith(".")

      - Checks that the domain does not start
        with a dot.
      - Example: .gmail.com is rejected.

   e) not domain.endswith(".")

      - Checks that the domain does not end
        with a dot.
      - Example: gmail.com. is rejected.

   f) " " not in formatted_email

      - Checks that the email does not contain
        ordinary spaces.
      - Email addresses containing spaces are rejected.

6. print("\nEmail formatting successful.")

   - Displays a success message if all conditions
     are satisfied.
   - \n creates a blank line before the message.

7. print("Original Email:", email)

   - Displays the original email entered by the user.

8. print("Formatted Email:", formatted_email)

   - Displays the cleaned email address.
   - It has no surrounding whitespace and is
     converted into lowercase.

9. print("Username:", username)

   - Displays the username portion of the email.
   - It is the text before the @ symbol.

10. print("Domain:", domain)

    - Displays the domain portion of the email.
    - It is the text after the @ symbol.

11. else:

    - Executes when one or more email validation
      conditions are not satisfied.

12. print("Invalid email format.")

    - Displays an error message when the email
      does not satisfy the basic validation rules.

13. else:

    - This else belongs to the first if statement.
    - It executes when the email does not contain
      an @ symbol.

14. print("Invalid email format: missing @ symbol.")

    - Displays an error message explaining that
      the @ symbol is missing.

==========================================
IMPORTANT PYTHON CONCEPTS:
==========================================

input()       : Takes input from the user.
strip()       : Removes whitespace from both ends.
lower()       : Converts text into lowercase.
in            : Checks whether something exists in a string.
partition()  : Divides a string into three parts.
startswith() : Checks the beginning of a string.
endswith()   : Checks the ending of a string.
not           : Reverses a Boolean condition.
and           : Requires all conditions to be True.
if            : Executes code when a condition is True.
else          : Executes code when a condition is False.
print()       : Displays output on the screen.

==========================================
FINAL NOTE:
==========================================

This program performs basic email formatting
and validation.

It checks:
- Whether the @ symbol exists.
- Whether the username is present.
- Whether the domain is present.
- Whether the domain contains a dot.
- Whether the domain starts or ends with a dot.
- Whether the email contains ordinary spaces.

IMPORTANT:
This is only basic email validation.
It does not guarantee that the email address
actually exists or can receive messages.

==========================================
"""