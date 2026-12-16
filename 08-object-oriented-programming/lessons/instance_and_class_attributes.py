# Create a Student class
class Student:

    # Class attribute shared by all students
    school_name = "ABC School"

    def __init__(self, name, age):
        # Instance attributes belong to individual objects
        self.name = name
        self.age = age


# Create student objects
student1 = Student("Rahim", 20)
student2 = Student("Karim", 22)

# Display instance attributes
print("Student 1:", student1.name)
print("Student 1 Age:", student1.age)

print("Student 2:", student2.name)
print("Student 2 Age:", student2.age)

# Display the shared class attribute
print("School:", Student.school_name)


# Explanation:
# 1. An instance attribute belongs to an individual object.
# 2. name and age are instance attributes.
# 3. Each student object has its own name and age.
# 4. A class attribute belongs to the class itself.
# 5. school_name is a class attribute.
# 6. Both student objects can access the same school_name.
# 7. We can access a class attribute using the class name.
# 8. Student.school_name accesses the school_name attribute.