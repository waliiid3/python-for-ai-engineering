# 1. Creating a dictionary
student = {
    "name": "Walid",
    "age": 22,
    "department": "Computer Science",
    "is_enrolled": True
}

empty_dictionary = {}

print("Student:", student)
print("Empty Dictionary:", empty_dictionary)

# 2. Accessing values
print("\nName:", student["name"])
print("Age:", student.get("age"))

# get() can provide a default value
print("GPA:", student.get("gpa", "Not Available"))

# 3. Adding new key-value pairs
student["gpa"] = 3.75
student["city"] = "Chattogram"

print("\nAfter Adding:", student)

# 4. Updating values
student["age"] = 23
student.update({"department": "Software Engineering"})

print("After Updating:", student)

# 5. Removing items
removed_city = student.pop("city")
print("\nRemoved City:", removed_city)

del student["is_enrolled"]
print("After Deleting:", student)

# 6. Dictionary methods
print("\nKeys:", student.keys())
print("Values:", student.values())
print("Items:", student.items())

# 7. Iterating through a dictionary
print("\nStudent Details:")

for key, value in student.items():
    print(f"{key}: {value}")

# 8. Checking whether a key exists
print("\nName Exists?", "name" in student)
print("GPA Exists?", "gpa" in student)

# 9. Dictionary length
print("\nNumber of Fields:", len(student))

# 10. Dictionary comprehension
squared_numbers = {
    number: number ** 2
    for number in range(1, 6)
}

print("\nSquared Numbers:", squared_numbers)
