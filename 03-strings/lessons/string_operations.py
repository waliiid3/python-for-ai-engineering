# Concatenation

first_name = "Walid"
last_name = "Talal"

full_name = first_name + " " + last_name

print("Concatenation:", full_name)


# Repetition

message = "Python "

print("\nRepetition:", message * 3)


# Membership operators

description = "Python is used in AI Engineering."

print("\nContains Python:", "Python" in description)
print("Contains Java:", "Java" in description)
print("Does Not Contain Java:", "Java" not in description)


# Comparing strings

first_language = "Python"
second_language = "Python"

print("\nStrings Equal:", first_language == second_language)


#  Escape characters

print("\nNew Line Example:")
print("Python\nAI Engineering")

print("\nTab Example:")
print("Python\tAI Engineering")

print("\nQuotation Example:")
print("He said, \"Python is interesting.\"")


# Raw strings

file_path = r"C:\Users\Walid\Documents\Python"

print("\nFile Path:", file_path)


# String length and whitespace

user_message = "  Learn Python  "

clean_message = user_message.strip()

print("\nOriginal Length:", len(user_message))
print("Cleaned Message:", clean_message)
print("Cleaned Length:", len(clean_message))


# Combining string operations

raw_text = "  PYTHON FOR AI ENGINEERING  "

processed_text = raw_text.strip().lower().replace("ai", "artificial intelligence")

print("\nRaw Text:", raw_text)
print("Processed Text:", processed_text)
