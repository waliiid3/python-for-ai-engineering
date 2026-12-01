
# Creating strings

first_name = "Walid"
last_name = 'Talal'

print("First Name:", first_name)
print("Last Name:", last_name)


# Different quotation marks

single_quote = 'Python'
double_quote = "Python"

print("\nSingle Quote:", single_quote)
print("Double Quote:", double_quote)


# Quotes inside strings

message = "Python is a 'powerful' programming language."

print("\nMessage:", message)


# Multiline strings

description = """
Python is a programming language.
It is widely used in:
- AI Engineering
- Backend Development
- Data Science
"""

print("\nDescription:")
print(description)


# String length

programming_language = "Python"

print("String:", programming_language)
print("Length:", len(programming_language))


# Empty strings

empty_string = ""

print("\nEmpty String:", empty_string)
print("Length:", len(empty_string))


# Checking data types

name = "Walid"
age = 22

print("\nName Type:", type(name))
print("Age Type:", type(age))


# Strings are immutable

language = "Python"

# This would raise a TypeError:
# language[0] = "J"

# Instead, create a new string.
language = "J" + language[1:]

print("\nUpdated Language:", language)
