from datetime import datetime

current_time = datetime.now()

print("DATE AND TIME REPORT")

print("Current date:", current_time.date())

print("Current time:", current_time.strftime("%H:%M:%S"))

print("Current year:", current_time.year)

print("Current month:", current_time.month)

print("Current day:", current_time.day)


# STEP-BY-STEP EXPLANATION
#
# 1. We import datetime from Python's datetime module.
# 2. datetime.now() gets the current date and time.
# 3. We store it in the current_time variable.
# 4. date() displays only the date.
# 5. strftime() formats the time as hours, minutes, and seconds.
# 6. year gives us the current year.
# 7. month gives us the current month.
# 8. day gives us the current day.
# 9. We print all the information as a simple report.