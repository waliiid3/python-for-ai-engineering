

# Iterate over a list

numbers = [10, 20, 30, 40, 50]

for number in numbers:
    print(number)


# Iterate over a string

language = "Python"

for character in language:
    print(character)


# Iterate over programming languages

programming_languages = [
    "Python",
    "Java",
    "JavaScript",
    "C++"
]

for language in programming_languages:
    print("Learning:", language)


# Calculate the total

numbers = [10, 20, 30, 40, 50]

total = 0

for number in numbers:
    total = total + number

print("\nTotal:", total)


# Conditional logic inside a loop

scores = [85, 45, 92, 67, 30]

for score in scores:

    if score >= 50:
        print(score, "Passed")
    else:
        print(score, "Failed")


# Count the number of items

items = ["Laptop", "Keyboard", "Mouse", "Monitor"]

count = 0

for item in items:
    count += 1

print("\nTotal items:", count)
