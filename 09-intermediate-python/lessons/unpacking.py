# Create a tuple
student = ("Rahim", 22, "Computer Science")

# Unpack the tuple into separate variables
name, age, department = student

print("Name:", name)
print("Age:", age)
print("Department:", department)

print()

# Unpack a list using the * operator
numbers = [10, 20, 30, 40, 50]

first, *middle, last = numbers

print("First:", first)
print("Middle:", middle)
print("Last:", last)

print()

# Unpack a dictionary using **
def display_student(name, age):
    print("Student Name:", name)
    print("Student Age:", age)


student_information = {
    "name": "Karim",
    "age": 24
}

display_student(**student_information)


# Explanation:
# 1. Unpacking means assigning collection items to separate variables.
# 2. The student tuple contains three values.
# 3. name, age, and department receive those values in order.
# 4. The number of variables should match the number of values
#    when using normal unpacking.
# 5. The * operator collects multiple remaining values into a list.
# 6. first receives the first number.
# 7. middle receives all numbers between the first and last.
# 8. last receives the final number.
# 9. The ** operator unpacks dictionary entries as keyword arguments.
# 10. The dictionary keys must match the function parameter names.
# 11. Unpacking makes it easier to work with structured data.