# Create a list of numbers
numbers = [40, 10, 30, 20, 50]

# Sort numbers in ascending order
ascending = sorted(numbers)

print("Ascending:", ascending)

# Sort numbers in descending order
descending = sorted(numbers, reverse=True)

print("Descending:", descending)

# Create a list of students
students = [
    {"name": "Rahim", "marks": 85},
    {"name": "Karim", "marks": 95},
    {"name": "Sara", "marks": 75}
]

# Sort students according to their marks
sorted_students = sorted(
    students,
    key=lambda student: student["marks"]
)

print("Students Sorted by Marks:")

for student in sorted_students:
    print(student["name"], student["marks"])


# Explanation:
# 1. sorted() creates a new sorted list without changing the original list.
# 2. By default, sorted() arranges numbers in ascending order.
# 3. reverse=True sorts values in descending order.
# 4. The students list contains dictionaries.
# 5. Each dictionary stores a student's name and marks.
# 6. The key parameter tells sorted() which value to use for sorting.
# 7. lambda creates a small anonymous function.
# 8. lambda student: student["marks"] returns a student's marks.
# 9. sorted() uses those marks to arrange the student dictionaries.
# 10. The for loop displays the sorted student information.