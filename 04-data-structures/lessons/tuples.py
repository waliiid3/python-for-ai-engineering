# 1. Creating tuples
coordinates = (10, 20)
student = ("Walid", 22, "Computer Science")
single_value = (100,)
empty_tuple = ()

print("Coordinates:", coordinates)
print("Student:", student)
print("Single Value:", single_value)
print("Empty Tuple:", empty_tuple)

# 2. Accessing elements
print("\nStudent Name:", student[0])
print("Student Age:", student[1])
print("Last Element:", student[-1])

# 3. Slicing
print("\nFirst Two Elements:", student[:2])

# 4. Tuples are immutable.
# The following would raise a TypeError:
# student[0] = "Ahmed"

# 5. Tuple methods
numbers = (10, 20, 30, 20, 40, 20)

print("\nCount of 20:", numbers.count(20))
print("Index of 30:", numbers.index(30))

# 6. Tuple unpacking
name, age, department = student

print("\nName:", name)
print("Age:", age)
print("Department:", department)

# 7. Extended unpacking
first, *middle, last = (10, 20, 30, 40, 50)

print("\nFirst:", first)
print("Middle:", middle)
print("Last:", last)

# 8. Joining tuples
first_tuple = (1, 2, 3)
second_tuple = (4, 5, 6)

combined_tuple = first_tuple + second_tuple
print("\nCombined Tuple:", combined_tuple)

# 9. Membership and iteration
print("\nIs 30 Present?", 30 in numbers)

for number in numbers:
    print(number)

# 10. Converting between list and tuple
number_list = list(numbers)
number_tuple = tuple(number_list)

print("\nList:", number_list)
print("Tuple:", number_tuple)
