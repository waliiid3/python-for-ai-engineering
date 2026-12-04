
dataset = [
    {"name": "Alice", "age": 21, "score": 85, "department": "AI"},
    {"name": "Bob", "age": 23, "score": 92, "department": "Backend"},
    {"name": "Charlie", "age": 22, "score": 78, "department": "AI"},
    {"name": "David", "age": 24, "score": 95, "department": "Backend"},
    {"name": "Emma", "age": 21, "score": 88, "department": "AI"}
]

print("========== DATASET ==========")

for record in dataset:
    print(record)

scores = [record["score"] for record in dataset]

average_score = sum(scores) / len(scores)

print("\nAverage Score:", round(average_score, 2))

highest_record = max(dataset, key=lambda record: record["score"])
lowest_record = min(dataset, key=lambda record: record["score"])

print("\nHighest Scoring Person:", highest_record["name"])
print("Highest Score:", highest_record["score"])

print("\nLowest Scoring Person:", lowest_record["name"])
print("Lowest Score:", lowest_record["score"])

departments = {
    record["department"] for record in dataset
}

print("\nDepartments:", departments)

department_counts = {}

for record in dataset:
    department = record["department"]

    department_counts[department] = (
        department_counts.get(department, 0) + 1
    )

print("\nDepartment Counts:")

for department, count in department_counts.items():
    print(f"{department}: {count}")

high_performers = [
    record for record in dataset
    if record["score"] > 85
]

print("\nHigh Performers:")

for person in high_performers:
    print(person["name"], person["score"])

average_age = sum(
    record["age"] for record in dataset
) / len(dataset)

print("\nAverage Age:", round(average_age, 2))


"""
==========================================
STEP-BY-STEP EXPLANATION
==========================================

STEP 1:
dataset is a list containing multiple dictionaries.

Each dictionary represents one person's record.

Each record contains a name, age, score, and department.


STEP 2:
A for loop iterates through the dataset.

Each record is printed individually.


STEP 3:
List comprehension extracts the score from every record.

record["score"] accesses the score key.

The result is a separate list of scores.

Example:
[85, 92, 78, 95, 88]


STEP 4:
sum(scores) adds all scores.

len(scores) counts the number of scores.

Dividing the total by the count calculates the average.


STEP 5:
max() finds the record with the highest score.

lambda tells max() to compare records by their score.


STEP 6:
min() finds the record with the lowest score.

It uses the same comparison approach as max().


STEP 7:
A set comprehension extracts department names.

Duplicate department names are automatically removed.

The result contains only unique departments.


STEP 8:
department_counts = {} creates an empty dictionary.

It will store department names as keys
and employee/student counts as values.


STEP 9:
A for loop iterates through every record.

The current department is extracted from the dictionary.


STEP 10:
department_counts.get(department, 0) retrieves
the current count for that department.

If the department does not exist, it starts at 0.

Adding 1 increases the count for the current record.


STEP 11:
items() retrieves each department and its count.

The for loop displays the department summary.


STEP 12:
List comprehension filters the dataset.

Only records whose score is greater than 85
are included in the high_performers list.


STEP 13:
A for loop displays the names and scores
of the high-performing individuals.


STEP 14:
A generator expression extracts ages.

sum() adds all ages together.

len(dataset) counts the number of records.

Dividing them calculates the average age.


IMPORTANT CONCEPT:
This exercise combines lists, dictionaries, sets,
comprehensions, loops, and basic data analysis.

These techniques are useful when processing
structured datasets in Python and AI applications.
"""
