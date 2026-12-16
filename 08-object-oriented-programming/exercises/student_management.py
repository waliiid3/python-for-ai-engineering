# Create a Student class
class Student:

    def __init__(self, name, student_id, marks):
        self.name = name
        self.student_id = student_id
        self.marks = marks

    # Calculate the average marks
    def calculate_average(self):
        total = 0

        for mark in self.marks:
            total = total + mark

        average = total / len(self.marks)

        return average

    # Display student information
    def display_information(self):
        print("Student Name:", self.name)
        print("Student ID:", self.student_id)
        print("Marks:", self.marks)
        print("Average:", self.calculate_average())


# Create student objects
student1 = Student("Rahim", 101, [80, 85, 90])
student2 = Student("Karim", 102, [75, 80, 85])

# Display student information
student1.display_information()

print()

student2.display_information()


# Explanation:
# 1. Student is a class representing a student.
# 2. The constructor receives the student's name, ID, and marks.
# 3. self.name stores the student's name.
# 4. self.student_id stores the student's ID.
# 5. self.marks stores the student's marks in a list.
# 6. calculate_average() calculates the average of the marks.
# 7. total = 0 initializes the variable used to calculate the sum.
# 8. The for loop processes each mark in the list.
# 9. total = total + mark adds each mark to the total.
# 10. len(self.marks) returns the number of marks.
# 11. The total is divided by the number of marks.
# 12. return sends the calculated average back to the caller.
# 13. display_information() displays all student information.
# 14. We create two separate Student objects.
# 15. Each object stores its own student information.