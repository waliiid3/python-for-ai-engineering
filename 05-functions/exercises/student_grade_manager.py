def calculate_average(scores):
    if not scores:
        return 0

    return sum(scores) / len(scores)


def determine_grade(average):
    if average >= 90:
        return "A"
    elif average >= 80:
        return "B"
    elif average >= 70:
        return "C"
    elif average >= 60:
        return "D"
    else:
        return "F"


def create_student(name, scores):
    average = calculate_average(scores)
    grade = determine_grade(average)

    return {
        "name": name,
        "scores": scores,
        "average": round(average, 2),
        "grade": grade
    }


def display_student(student):
    print("\n========== STUDENT REPORT ==========")
    print("Name:", student["name"])
    print("Scores:", student["scores"])
    print("Average:", student["average"])
    print("Grade:", student["grade"])


def main():
    name = input("Enter student name: ")

    scores = []

    number_of_subjects = int(input("How many subjects? "))

    if number_of_subjects <= 0:
        print("You must enter at least one subject.")
        return

    for index in range(number_of_subjects):
        score = float(
            input(f"Enter score for subject {index + 1}: ")
        )

        if score < 0 or score > 100:
            print("Score must be between 0 and 100.")
            return

        scores.append(score)

    student = create_student(name, scores)

    display_student(student)


main()


# ==========================================
# STEP-BY-STEP EXPLANATION
# ==========================================

# STEP 1:
# calculate_average() calculates the average of the scores.
# It returns zero when the list is empty.

# STEP 2:
# determine_grade() receives the average and determines
# the corresponding letter grade.

# STEP 3:
# create_student() combines the average and grade functions.
# It returns a dictionary containing student information.

# STEP 4:
# display_student() receives the dictionary and displays
# the student's complete report.

# STEP 5:
# main() controls the overall program.

# STEP 6:
# The user enters the student's name and number of subjects.

# STEP 7:
# A for loop collects the score for each subject.

# STEP 8:
# Each score is validated to ensure it is between 0 and 100.

# STEP 9:
# Valid scores are added to the scores list.

# STEP 10:
# create_student() generates the student's record.

# STEP 11:
# display_student() prints the final report.

# IMPORTANT:
# Each function has one clear responsibility.
