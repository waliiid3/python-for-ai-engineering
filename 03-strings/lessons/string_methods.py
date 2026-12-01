text = "Python for AI Engineering"

# Changing letter cases

print("Original:", text)
print("Uppercase:", text.upper())
print("Lowercase:", text.lower())
print("Title Case:", text.title())
print("Capitalized:", text.capitalize())


# Removing whitespace

user_input = "   Walid Talal   "

print("\nOriginal:", repr(user_input))
print("Strip:", repr(user_input.strip()))
print("Left Strip:", repr(user_input.lstrip()))
print("Right Strip:", repr(user_input.rstrip()))


# Example 3: Replacing text

message = "I am learning Java."

updated_message = message.replace("Java", "Python")

print("\nOriginal:", message)
print("Updated:", updated_message)


# Splitting strings

programming_languages = "Python,Java,JavaScript,C++"

languages = programming_languages.split(",")

print("\nLanguages:", languages)


# Joining strings

words = ["Python", "for", "AI", "Engineering"]

sentence = " ".join(words)

print("Joined Sentence:", sentence)


# Finding text

description = "Python is useful for AI Engineering."

print("\nFind Python:", description.find("Python"))
print("Find AI:", description.find("AI"))
print("Find Java:", description.find("Java"))


# Checking string content

username = "walid123"

print("\nIs Alphanumeric:", username.isalnum())
print("Is Alphabetic:", username.isalpha())
print("Is Numeric:", username.isnumeric())
print("Is Lowercase:", username.islower())


# Checking prefixes and suffixes

filename = "machine_learning.py"

print("\nStarts With machine:", filename.startswith("machine"))
print("Ends With py:", filename.endswith(".py"))
