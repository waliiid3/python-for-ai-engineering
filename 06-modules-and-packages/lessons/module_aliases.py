import math as m
import statistics as stats

number = 64

print("Square root:", m.sqrt(number))


scores = [70, 80, 90, 100]

print("Average:", stats.mean(scores))


# STEP-BY-STEP EXPLANATION
#
# 1. An alias gives a module a shorter name.
# 2. math as m means we can use m instead of math.
# 3. statistics as stats means we can use stats instead of statistics.
# 4. m.sqrt() calculates the square root.
# 5. stats.mean() calculates the average.
# 6. Aliases make some imports shorter to write.