
"""
====================================================
              USER REGISTRATION SYSTEM
====================================================

Objective:
Collect user information and store it using
appropriate Python data types.

Topics Covered:
- input()
- Variables
- String (str)
- Integer (int)
- Float (float)
- Type Conversion
- type()

====================================================
"""

print("========== USER REGISTRATION ==========")

full_name = input("Enter your full name: ")
age = int(input("Enter your age: "))
email = input("Enter your email address: ")
country = input("Enter your country: ")
education_level = input("Enter your education level: ")
years_of_experience = float(input("Years of programming experience: "))




print("\n========== REGISTRATION PROFILE ==========")

print("Full Name:", full_name)
print("Age:", age)
print("Email Address:", email)
print("Country:", country)
print("Education Level:", education_level)
print("Programming Experience:", years_of_experience, "years")




print("\n========== DATA TYPE INFORMATION ==========")

print("Full Name:", type(full_name))
print("Age:", type(age))
print("Email:", type(email))
print("Country:", type(country))
print("Education Level:", type(education_level))
print("Programming Experience:", type(years_of_experience))



