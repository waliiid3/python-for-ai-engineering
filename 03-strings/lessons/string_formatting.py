# Basic concatenation

first_name = "Walid"
last_name = "Talal"

full_name = first_name + " " + last_name

print("Full Name:", full_name)


# f-strings

name = "Walid"
age = 22
country = "Bangladesh"

profile = f"My name is {name}. I am {age} years old and I live in {country}."

print("\nProfile:")
print(profile)


# Expressions inside f-strings

number_a = 20
number_b = 30

print("\nSum:", f"{number_a} + {number_b} = {number_a + number_b}")


# format() method

product = "Laptop"
price = 85000

product_message = "Product: {}, Price: {}".format(product, price)

print("\n", product_message)


# Named placeholders

student_message = "Student: {name}, Score: {score}".format(
    name="Walid",
    score=95
)

print("\n", student_message)


# Decimal formatting

price = 1234.56789

print("\nOriginal Price:", price)
print(f"Formatted Price: {price:.2f}")


# Percentage formatting

completion = 0.85

print(f"\nCourse Completion: {completion:.0%}")


# Number formatting

total_users = 1250000

print(f"\nTotal Users: {total_users:,}")


# Alignment

language = "Python"

print("\nLeft Alignment:", f"{language:<15}")
print("Right Alignment:", f"{language:>15}")
print("Center Alignment:", f"{language:^15}")
