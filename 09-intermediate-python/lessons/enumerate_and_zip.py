# Create a list of student names
students = ["Rahim", "Karim", "Sara"]

# Use enumerate() to get each student's position
for index, name in enumerate(students):
    print(index, name)

print()

# Create two lists
names = ["Rahim", "Karim", "Sara"]
marks = [85, 90, 95]

# Use zip() to combine both lists
for name, mark in zip(names, marks):
    print(name, "scored", mark)


# Explanation:
# 1. enumerate() allows us to access an item's position and value.
# 2. The students list contains three names.
# 3. enumerate(students) produces an index and a name for each item.
# 4. index stores the current position.
# 5. name stores the current student name.
# 6. By default, enumerate() starts counting from zero.
# 7. zip() combines items from multiple collections.
# 8. zip(names, marks) combines each name with its corresponding mark.
# 9. The for loop receives each pair using two variables.
# 10. These functions are useful when processing datasets and records.