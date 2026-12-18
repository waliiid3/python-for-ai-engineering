# Create a list containing uncleaned names
names = [" rahim ", "karim", "", " sara ", "  ", "David"]

# Remove extra spaces from each name
cleaned_names = [name.strip() for name in names]

# Remove empty names
cleaned_names = [name for name in cleaned_names if name != ""]

# Convert names to uppercase
cleaned_names = [name.upper() for name in cleaned_names]

# Display the cleaned names
print("Cleaned Names:", cleaned_names)

# Create a dictionary containing each name and its length
name_lengths = {
    name: len(name)
    for name in cleaned_names
}

print("Name Lengths:", name_lengths)


# Explanation:
# 1. The names list contains names with extra spaces and empty values.
# 2. strip() removes spaces from the beginning and end of a string.
# 3. The first list comprehension cleans the spaces from each name.
# 4. The second list comprehension removes empty strings.
# 5. The condition name != "" keeps only non-empty names.
# 6. upper() converts each name into uppercase letters.
# 7. The third list comprehension converts all cleaned names.
# 8. The dictionary comprehension creates a dictionary.
# 9. Each name becomes a dictionary key.
# 10. len(name) calculates the number of characters in each name.
# 11. This exercise demonstrates list and dictionary comprehensions.