language = "Python"

# Positive indexing

print("First Character:", language[0])
print("Second Character:", language[1])
print("Third Character:", language[2])


# Negative indexing

print("\nLast Character:", language[-1])
print("Second Last Character:", language[-2])


# Accessing characters

print("\nFull String:", language)

for index in range(len(language)):
    print("Index:", index, "Character:", language[index])


# Basic slicing

# Slicing Syntax : string[start:stop:step]

print("\nFirst Three Characters:", language[0:3])
print("Characters 2 to 5:", language[1:5])


# Omitting slice boundaries

print("\nFrom Beginning:", language[:3])
print("To End:", language[3:])


# Step in slicing

print("\nEvery Second Character:", language[::2])


# Reverse a string using slicing

print("\nReversed String:", language[::-1])


# Copying a string using slicing

copied_language = language[:]

print("Copied String:", copied_language)
