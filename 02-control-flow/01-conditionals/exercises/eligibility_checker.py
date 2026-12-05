age = int(input("Enter your age: "))

education = input("Enter your education (Bachelor/Master/PhD): ")

experience = int(input("Enter your years of experience: "))


if age < 18:
    print("You are not eligible. Minimum age is 18.")

elif education.lower() != "bachelor" and education.lower() != "master" and education.lower() != "phd":
    print("You are not eligible. You need a Bachelor's degree or higher.")

elif experience < 1:
    print("You are not eligible. You need at least 1 year of experience.")

else:
    print("Congratulations! You are eligible for this job.")


# STEP-BY-STEP EXPLANATION
#
# 1. We ask the user for their age.
# 2. We ask for their education level.
# 3. We ask how many years of experience they have.
# 4. The first if checks whether the person is at least 18.
# 5. The second condition checks whether their education is accepted.
# 6. lower() makes the education comparison case-insensitive.
# 7. The third condition checks whether they have at least one year of experience.
# 8. If all three requirements are satisfied, else executes.
# 9. The program displays the eligibility result.