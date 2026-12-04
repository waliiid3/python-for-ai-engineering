# 1. List of dictionaries
students = [
    {
        "id": 1,
        "name": "Ahmed",
        "age": 21,
        "skills": ["Python", "SQL"]
    },
    {
        "id": 2,
        "name": "Bahar",
        "age": 22,
        "skills": ["Java", "Spring Boot"]
    },
    {
        "id": 3,
        "name": "Samil",
        "age": 20,
        "skills": ["Python", "Machine Learning"]
    }
]

print("All Students:", students)

# 2. Accessing nested values
print("\nFirst Student:", students[0])
print("First Student Name:", students[0]["name"])
print("First Student Skills:", students[0]["skills"])
print("First Skill:", students[0]["skills"][0])

# 3. Updating nested values
students[0]["age"] = 22
students[0]["skills"].append("Git")

print("\nUpdated First Student:", students[0])

# 4. Adding a new record
students.append({
    "id": 4,
    "name": "Daud",
    "age": 23,
    "skills": ["Docker", "Linux"]
})

# 5. Iterating through nested data
print("\nStudent Directory:")

for student in students:
    print(f"Name: {student['name']}")
    print(f"Age: {student['age']}")
    print(f"Skills: {', '.join(student['skills'])}")
    print("-" * 30)

# 6. Dictionary containing lists
course = {
    "title": "Python for AI Engineering",
    "topics": ["Variables", "Loops", "Strings"],
    "students": ["Alice", "Bob", "Charlie"]
}

course["topics"].append("Data Structures")
course["students"].append("David")

print("\nCourse Information:", course)

# 7. Nested dictionaries
company = {
    "name": "Tech Solutions",
    "employees": {
        "employee_101": {
            "name": "Karim",
            "department": "Engineering"
        },
        "employee_102": {
            "name": "Mehmed",
            "department": "Data Science"
        }
    }
}

print("\nCompany:", company["name"])
print("Employee 101:", company["employees"]["employee_101"]["name"])

# 8. Iterating through nested dictionaries
for employee_id, details in company["employees"].items():
    print(f"{employee_id}: {details['name']} - {details['department']}")
