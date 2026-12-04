# 1. Creating lists
student_names = ["Alice", "Bob", "Charlie"]
scores = [85, 92, 78, 95]
mixed_data = ["Walid", 22, True, 4.00]
empty_list = []

print("Student Names:", student_names)
print("Scores:", scores)
print("Mixed Data:", mixed_data)
print("Empty List:", empty_list)

# 2. Accessing elements
print("\nFirst Student:", student_names[0])
print("Last Student:", student_names[-1])

# 3. Slicing
print("\nFirst Two Students:", student_names[0:2])
print("All Except First:", student_names[1:])
print("Reversed Names:", student_names[::-1])

# 4. Updating elements
student_names[1] = "David"
print("\nUpdated Names:", student_names)

# 5. Adding elements
student_names.append("Emma")
student_names.insert(1, "Frank")
student_names.extend(["Grace", "Henry"])
print("After Adding:", student_names)

# 6. Removing elements
student_names.remove("Frank")
removed_student = student_names.pop()
print("Removed Student:", removed_student)
print("After Removing:", student_names)

# 7. Useful list methods
print("\nNumber of Students:", len(student_names))
print("Number of 85 Scores:", scores.count(85))
print("Position of 95:", scores.index(95))

scores.sort()
print("Sorted Scores:", scores)

scores.reverse()
print("Reversed Scores:", scores)

# 8. Iterating through a list
print("\nStudent List:")
for student in student_names:
    print(student)

# 9. Checking membership
print("\nIs Alice Registered?", "Alice" in student_names)
print("Is Bob Registered?", "Bob" in student_names)

# 10. List comprehension
squared_numbers = [number ** 2 for number in range(1, 6)]
print("\nSquared Numbers:", squared_numbers)
