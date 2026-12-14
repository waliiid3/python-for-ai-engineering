# Ask for student information
name = input("Enter student name: ")
age = input("Enter student age: ")
grade = input("Enter student grade: ")

# Save the student information
with open("07-file-handling-and-exceptions/students.txt", "a") as file:
    file.write("Name: " + name + "\n")
    file.write("Age: " + age + "\n")
    file.write("Grade: " + grade + "\n")
    file.write("--------------------\n")

print("\nStudent record saved successfully!")

# Read all student records
with open("07-file-handling-and-exceptions/students.txt", "r") as file:
    records = file.read()

print("\nAll Student Records:")
print(records)

# Explanation:
# 1. We collect the student's name, age, and grade.
# 2. We open students.txt using append mode ("a").
# 3. append mode adds new records without deleting old records.
# 4. write() saves each piece of information on a new line.
# 5. We open the same file in read mode ("r").
# 6. read() retrieves all saved student records.
# 7. We print the records so the user can see them.