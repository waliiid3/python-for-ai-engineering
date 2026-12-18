# Create student records
students = [
    {"name": "Rahim", "marks": [80, 85, 90]},
    {"name": "Karim", "marks": [70, 75, 80]},
    {"name": "Sara", "marks": [90, 95, 100]},
    {"name": "David", "marks": [60, 65, 70]}
]

# Calculate the average marks for each student
for student in students:
    average = sum(student["marks"]) / len(student["marks"])

    student["average"] = average

# Sort students by average marks in descending order
sorted_students = sorted(
    students,
    key=lambda student: student["average"],
    reverse=True
)

# Display the student report
print("Student Performance Report:")

for index, student in enumerate(sorted_students, start=1):
    print(
        index,
        student["name"],
        "- Average:",
        student["average"]
    )


# Explanation:
# 1. The students list contains dictionaries representing student records.
# 2. Each student dictionary stores a name and a list of marks.
# 3. The first for loop processes each student.
# 4. sum() calculates the total marks.
# 5. len() counts the number of marks.
# 6. Dividing the total by the number of marks calculates the average.
# 7. student["average"] adds the calculated average to the dictionary.
# 8. sorted() creates a new list sorted by student averages.
# 9. lambda selects the average value for sorting.
# 10. reverse=True sorts students from highest average to lowest.
# 11. enumerate() provides each student's position and information.
# 12. start=1 makes the displayed positions begin at one.
# 13. This exercise combines dictionaries, loops, sorting,
#     lambda functions, and enumerate().