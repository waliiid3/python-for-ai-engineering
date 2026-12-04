# 1. Comparing data structures
sample_list = [10, 20, 30, 20]
sample_tuple = (10, 20, 30, 20)
sample_set = {10, 20, 30, 20}
sample_dictionary = {
    "first": 10,
    "second": 20,
    "third": 30
}

print("List:", sample_list)
print("Tuple:", sample_tuple)
print("Set:", sample_set)
print("Dictionary:", sample_dictionary)

# 2. Mutable vs immutable
# Lists, sets, and dictionaries are mutable.
# Tuples are immutable.

sample_list[0] = 100
sample_set.add(40)
sample_dictionary["fourth"] = 40

print("\nUpdated List:", sample_list)
print("Updated Set:", sample_set)
print("Updated Dictionary:", sample_dictionary)

# A tuple cannot be updated directly:
# sample_tuple[0] = 100  # TypeError

# 3. Converting between structures
numbers = [1, 2, 2, 3, 4, 4, 5]

numbers_tuple = tuple(numbers)
numbers_set = set(numbers)
numbers_list_again = list(numbers_set)

print("\nOriginal List:", numbers)
print("Converted Tuple:", numbers_tuple)
print("Converted Set:", numbers_set)
print("Converted List:", numbers_list_again)

# 4. Membership testing
print("\nIs 3 in the list?", 3 in numbers)
print("Is 10 in the tuple?", 10 in numbers_tuple)
print("Is 5 in the set?", 5 in numbers_set)

# 5. Iterating through structures
for number in numbers:
    print("List Item:", number)

for key, value in sample_dictionary.items():
    print(f"Dictionary Item: {key} = {value}")

# 6. Choosing a suitable data structure

# Use a list when order and modification are important.
tasks = ["Study Python", "Practice coding"]

# Use a tuple for a fixed collection.
location = (22.3569, 91.7832)

# Use a set when uniqueness matters.
registered_users = {"user_1", "user_2", "user_3"}

# Use a dictionary for key-value relationships.
user_profile = {
    "username": "walid",
    "active": True
}

print("\nTasks:", tasks)
print("Location:", location)
print("Registered Users:", registered_users)
print("User Profile:", user_profile)
