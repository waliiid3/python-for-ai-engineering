# 1. Creating sets
numbers = {1, 2, 3, 4, 5}
duplicate_numbers = {1, 2, 2, 3, 3, 4}
empty_set = set()

print("Numbers:", numbers)
print("Duplicates Removed:", duplicate_numbers)
print("Empty Set:", empty_set)

# 2. Adding elements
numbers.add(6)
numbers.update([7, 8, 9])

print("\nAfter Adding:", numbers)

# 3. Removing elements
numbers.remove(9)
numbers.discard(100)  # No error if missing
removed_value = numbers.pop()

print("Removed Value:", removed_value)
print("After Removing:", numbers)

# 4. Membership testing
print("\nIs 3 Present?", 3 in numbers)
print("Is 100 Present?", 100 in numbers)

# 5. Set union
python_students = {"Alice", "Bob", "Charlie"}
java_students = {"Bob", "David", "Emma"}

all_students = python_students.union(java_students)
print("\nAll Students:", all_students)

# 6. Set intersection
common_students = python_students.intersection(java_students)
print("Common Students:", common_students)

# 7. Set difference
only_python = python_students.difference(java_students)
print("Only Python:", only_python)

# 8. Symmetric difference
different_students = python_students.symmetric_difference(java_students)
print("Students in Exactly One Set:", different_students)

# 9. Subset and superset
basic_skills = {"Python", "Git"}
all_skills = {"Python", "Git", "SQL", "Linux"}

print("\nIs Subset?", basic_skills.issubset(all_skills))
print("Is Superset?", all_skills.issuperset(basic_skills))

# 10. Removing duplicates from a list
user_ids = [101, 102, 101, 103, 102, 104]
unique_user_ids = set(user_ids)

print("\nOriginal IDs:", user_ids)
print("Unique IDs:", unique_user_ids)

# Convert back to a list if needed
unique_user_list = list(unique_user_ids)
print("Unique ID List:", unique_user_list)
