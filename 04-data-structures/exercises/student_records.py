
students = []

number_of_students = int(input("How many students? "))

for index in range(number_of_students):
    print(f"\nEnter details for student {index + 1}")

    name = input("Name: ")
    age = int(input("Age: "))
    score = float(input("Score: "))

    student = {
        "name": name,
        "age": age,
        "score": score
    }

    students.append(student)

print("\n========== STUDENT RECORDS ==========")

for student in students:
    print(
        f"Name: {student['name']} | "
        f"Age: {student['age']} | "
        f"Score: {student['score']}"
    )

if students:
    average_score = sum(
        student["score"] for student in students
    ) / len(students)

    highest_score_student = max(
        students,
        key=lambda student: student["score"]
    )

    print("\nAverage Score:", round(average_score, 2))
    print("Highest Scoring Student:", highest_score_student["name"])
    print("Highest Score:", highest_score_student["score"])


"""
==========================================
STEP-BY-STEP EXPLANATION
==========================================

STEP 1:
students = []

Creates an empty list to store multiple student records.


STEP 2:
number_of_students = int(input("How many students? "))

input() asks the user how many students they want to register.
int() converts the entered string into an integer.


STEP 3:
for index in range(number_of_students):

range(number_of_students) determines how many times
the for loop will execute.


STEP 4:
name = input("Name: ")
age = int(input("Age: "))
score = float(input("Score: "))

Collects each student's name, age, and score.

int() converts age into an integer.
float() converts score into a decimal number.


STEP 5:
student = {
    "name": name,
    "age": age,
    "score": score
}

A dictionary is created for each student.

The dictionary stores the student's name, age, and score
using key-value pairs.


STEP 6:
students.append(student)

Adds the current student's dictionary to the students list.


STEP 7:
for student in students:

Another for loop iterates through the students list.

Each student dictionary is accessed one at a time.

student["name"], student["age"], and student["score"]
retrieve the corresponding values.


STEP 8:
if students:

Checks whether the list contains any records.

An empty list evaluates to False.


STEP 9:
average_score = sum(
    student["score"] for student in students
) / len(students)

sum() adds all student scores together.

len() counts the number of students.

Dividing the total score by the number of students
calculates the average score.


STEP 10:
highest_score_student = max(
    students,
    key=lambda student: student["score"]
)

max() finds the student with the highest score.

The lambda function tells max() to compare students
using the value stored under the "score" key.


STEP 11:
round(average_score, 2)

Limits the displayed average to two decimal places.


IMPORTANT CONCEPT:

This exercise uses a LIST OF DICTIONARIES.

The list stores multiple students, and each dictionary
stores information about one individual student.
"""
