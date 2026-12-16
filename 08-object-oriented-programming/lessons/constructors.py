# Create a Student class
class Student:

    # Constructor runs automatically when an object is created
    def __init__(self, name, age):
        self.name = name
        self.age = age

    # Display student information
    def display_information(self):
        print("Name:", self.name)
        print("Age:", self.age)


# Create student objects with different information
student1 = Student("Rahim", 22)
student2 = Student("Karim", 24)

# Display information
student1.display_information()

print()

student2.display_information()


# Explanation:
# 1. __init__() is a special method called a constructor.
# 2. Python automatically calls the constructor when an object is created.
# 3. self refers to the current object.
# 4. name and age are parameters passed when creating an object.
# 5. self.name stores the name inside the current object.
# 6. self.age stores the age inside the current object.
# 7. student1 and student2 are two separate objects.
# 8. Each object stores its own name and age.
# 9. We use self.name and self.age to access object information.