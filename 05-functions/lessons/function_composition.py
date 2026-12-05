# Function 1: Clean a name.

def clean_name(name):
    return name.strip().title()


# Function 2: Calculate average.

def calculate_average(scores):
    if not scores:
        return 0

    return sum(scores) / len(scores)


# Function 3: Determine a grade.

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


# Function 4: Generate a complete report.

def generate_student_report(student):

    name = clean_name(student["name"])

    average = calculate_average(student["scores"])

    grade = determine_grade(average)

    return {
        "name": name,
        "average": round(average, 2),
        "grade": grade
    }


# Main program.

student = {
    "name": "  alice johnson  ",
    "scores": [85, 90, 88, 92]
}

report = generate_student_report(student)

print("========== STUDENT REPORT ==========")
print("Name:", report["name"])
print("Average:", report["average"])
print("Grade:", report["grade"])


# ==========================================
# STEP-BY-STEP EXPLANATION
# ==========================================

# STEP 1:
# clean_name() removes whitespace from both ends
# and capitalizes each word.

# STEP 2:
# calculate_average() receives a list of scores.
# It checks whether the list is empty.
# Otherwise, it calculates the average.

# STEP 3:
# determine_grade() receives the average score.
# Conditional statements determine the grade.

# STEP 4:
# generate_student_report() combines smaller functions.
# It cleans the name, calculates the average,
# and determines the grade.

# STEP 5:
# The final report is returned as a dictionary.

# STEP 6:
# The main program calls generate_student_report()
# and displays the returned information.

# IMPORTANT:
# Function composition makes larger programs easier
# to organize, test, and maintain.
