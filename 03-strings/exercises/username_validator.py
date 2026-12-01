username = input("Enter a username: ")

# Remove surrounding whitespace
username = username.strip()

# Calculate username length
username_length = len(username)

# Validation checks
if username_length < 5:
    print("Invalid username: Minimum 5 characters required.")

elif username_length > 15:
    print("Invalid username: Maximum 15 characters allowed.")

elif not username.isalnum():
    print("Invalid username: Only letters and numbers are allowed.")

else:
    print("Username is valid!")

    print("\n========== USERNAME DETAILS ==========")
    print("Username:", username)
    print("Length:", username_length)
    print("Contains Only Letters and Numbers:", username.isalnum())
    print("Is Lowercase:", username.islower())


"""
This program checks whether a username is valid
according to specific validation rules.

The username must:
1. Contain at least 5 characters.
2. Contain no more than 15 characters.
3. Contain only letters and numbers.
4. Not contain spaces or special characters.

If all conditions are satisfied, the program
displays the username details.

------------------------------------------
1. username = input("Enter a username: ")
------------------------------------------

- The input() function asks the user to enter
  a username.
- The entered username is stored in the
  variable username.

Example:
    John123

------------------------------------------
2. username = username.strip()
------------------------------------------

- The strip() method removes unnecessary
  whitespace from the beginning and end
  of the username.
- It does not remove spaces between characters.
- The cleaned username is stored back into
  the same variable.

Example:
    Original: "  John123  "
    Cleaned:  "John123"

------------------------------------------
3. username_length = len(username)
------------------------------------------

- The len() function counts the total number
  of characters in the username.
- The result is stored in username_length.

Example:
    Username: John123
    Length: 7

------------------------------------------
4. if username_length < 5:
------------------------------------------

- Checks whether the username contains
  fewer than 5 characters.
- The < operator means less than.
- If the condition is True, the username
  is considered too short.

Example:
    Username: Ali
    Length: 3

    3 < 5 is True.

- The program displays an error message.

------------------------------------------
5. elif username_length > 15:
------------------------------------------

- elif means "else if".
- Checks whether the username contains
  more than 15 characters.
- The > operator means greater than.
- If the condition is True, the username
  is considered too long.

Example:
    Username: VeryLongUsername123
    Length: 19

    19 > 15 is True.

- The program displays an error message.

------------------------------------------
6. elif not username.isalnum():
------------------------------------------

- The isalnum() method checks whether
  all characters are letters or numbers.
- It returns True if every character
  is an alphabet letter or a number.
- It returns False if the username contains
  spaces or special characters.
- The not operator reverses the result.

Example 1:
    username = "John123"
    username.isalnum() = True

Example 2:
    username = "John@123"
    username.isalnum() = False

- Because of the not operator:

    not False = True

- Therefore, the invalid username message
  is displayed.

------------------------------------------
7. else:
------------------------------------------

- The else block executes when all previous
  conditions are False.
- This means the username satisfies all
  validation requirements.
- The program displays:

    Username is valid!

------------------------------------------
8. print("\n========== USERNAME DETAILS ==========")
------------------------------------------

- Displays a heading for the username details.
- \n creates a blank line before the heading.

------------------------------------------
9. print("Username:", username)
------------------------------------------

- Displays the valid username entered
  by the user.

------------------------------------------
10. print("Length:", username_length)
------------------------------------------

- Displays the total number of characters
  in the username.

------------------------------------------
11. print("Contains Only Letters and Numbers:",
          username.isalnum())
------------------------------------------

- The isalnum() method checks whether
  the username contains only letters
  and numbers.
- Displays True if the condition is satisfied.
- Displays False otherwise.

------------------------------------------
12. print("Is Lowercase:", username.islower())
------------------------------------------

- The islower() method checks whether
  all cased alphabetic characters are
  lowercase.
- It returns True if all cased letters
  are lowercase.
- It returns False if any uppercase letter
  exists.

Example 1:
    username = "john123"
    username.islower() = True

Example 2:
    username = "John123"
    username.islower() = False

==========================================
IMPORTANT PYTHON CONCEPTS:
==========================================

input()       : Takes input from the user.
strip()       : Removes whitespace from both ends.
len()         : Counts the number of characters.
if            : Checks a condition.
elif          : Checks another condition.
else          : Executes when previous conditions fail.
isalnum()     : Checks for letters and numbers only.
islower()     : Checks whether cased letters are lowercase.
not           : Reverses a Boolean result.
<             : Less than operator.
>             : Greater than operator.
print()       : Displays output on the screen.

==========================================
FINAL NOTE:
==========================================

This program validates a username using three
main conditions:

1. Minimum length: 5 characters.
2. Maximum length: 15 characters.
3. Only letters and numbers are allowed.

IMPORTANT:
- Spaces at the beginning and end are removed.
- Spaces inside the username are not allowed.
- Special characters such as @, #, $, and !
  are not allowed.
- Uppercase and lowercase letters are both allowed.
- The islower() method only displays information;
  it does not affect username validation.

==========================================
"""