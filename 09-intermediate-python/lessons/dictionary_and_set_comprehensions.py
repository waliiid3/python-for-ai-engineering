# Create a list of numbers
numbers = [1, 2, 3, 4, 5]

# Create a dictionary containing each number and its square
squares = {number: number * number for number in numbers}

print("Squares Dictionary:", squares)

# Create a set containing unique even numbers
values = [1, 2, 2, 3, 4, 4, 5, 6]

even_numbers = {number for number in values if number % 2 == 0}

print("Unique Even Numbers:", even_numbers)

# Create a dictionary from student names and marks
students = ["Rahim", "Karim", "Sara"]
marks = [85, 90, 95]

student_marks = {
    name: mark
    for name, mark in zip(students, marks)
}

print("Student Marks:", student_marks)


# Explanation:
# 1. A dictionary comprehension creates a dictionary using a short expression.
# 2. The squares dictionary stores numbers as keys and their squares as values.
# 3. number is used as the dictionary key.
# 4. number * number is used as the dictionary value.
# 5. A set comprehension creates a set using a short expression.
# 6. Sets automatically remove duplicate values.
# 7. The if condition selects only even numbers.
# 8. zip() combines names and marks into pairs.
# 9. Each name becomes a dictionary key.
# 10. Each mark becomes the value associated with that name.
# 11. Comprehensions help create collections without writing longer loops.