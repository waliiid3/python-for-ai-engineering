def calculate_average(scores):
    total = 0

    for score in scores:
        total = total + score

    average = total / len(scores)

    return average


def calculate_grade(average):
    if average >= 80:
        return "A"

    elif average >= 70:
        return "B"

    elif average >= 60:
        return "C"

    elif average >= 50:
        return "D"

    else:
        return "F"


student = {
    "name": "Alex",
    "scores": [85, 90, 78, 92, 88]
}

average = calculate_average(student["scores"])

grade = calculate_grade(average)

print("STUDENT REPORT")

print("Name:", student["name"])

print("Scores:", student["scores"])

print("Average:", average)

print("Grade:", grade)


# STEP-BY-STEP EXPLANATION
#
# 1. We create calculate_average() to calculate the average score.
# 2. total starts at 0.
# 3. The for loop visits every score in the list.
# 4. Each score is added to total.
# 5. We divide total by the number of scores.
# 6. The function returns the average.
# 7. calculate_grade() receives the average.
# 8. if and elif statements determine the student's grade.
# 9. We create a dictionary called student.
# 10. The dictionary stores the student's name and scores.
# 11. student["scores"] accesses the student's score list.
# 12. We call both functions and display the report.