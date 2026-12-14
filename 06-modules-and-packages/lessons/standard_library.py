import random
import statistics
from datetime import datetime

# Random module

number = random.randint(1, 100)

print("Random number:", number)


# Statistics module

scores = [80, 90, 70, 85, 95]

average = statistics.mean(scores)

print("Average score:", average)


# Datetime module

current_time = datetime.now()

print("Current date and time:", current_time)


# STEP-BY-STEP EXPLANATION
#
# 1. random is used to generate random values.
# 2. randint(1, 100) generates a number between 1 and 100.
# 3. statistics is used for mathematical statistics.
# 4. statistics.mean() calculates the average of a list.
# 5. datetime helps us work with dates and times.
# 6. datetime.now() gives us the current date and time.
# 7. These modules are already included with Python.