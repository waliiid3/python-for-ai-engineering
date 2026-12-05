score = float(input("Enter your exam score (0-100): "))


if score < 0 or score > 100:
    print("Invalid score.")

elif score >= 90:
    print("Your grade is A+.")

elif score >= 80:
    print("Your grade is A.")

elif score >= 70:
    print("Your grade is B.")

elif score >= 60:
    print("Your grade is C.")

elif score >= 50:
    print("Your grade is D.")

else:
    print("Your grade is F.")


# STEP-BY-STEP EXPLANATION
#
# 1. input() asks the user to enter their exam score.
# 2. float() converts the score into a number.
# 3. The first condition checks whether the score is between 0 and 100.
# 4. If the score is 90 or higher, the grade is A+.
# 5. If the score is 80 or higher, the grade is A.
# 6. If the score is 70 or higher, the grade is B.
# 7. If the score is 60 or higher, the grade is C.
# 8. If the score is 50 or higher, the grade is D.
# 9. Otherwise, the grade is F.
# 10. Python stops checking after finding the first True condition.