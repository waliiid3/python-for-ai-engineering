
def calculate_average(numbers):
    if not numbers:
        return 0

    return sum(numbers) / len(numbers)


def find_highest(numbers):
    if not numbers:
        return None

    return max(numbers)


def find_lowest(numbers):
    if not numbers:
        return None

    return min(numbers)


def find_even_numbers(numbers):
    return [
        number for number in numbers
        if number % 2 == 0
    ]


def find_odd_numbers(numbers):
    return [
        number for number in numbers
        if number % 2 != 0
    ]


def calculate_statistics(numbers):
    return {
        "count": len(numbers),
        "total": sum(numbers),
        "average": calculate_average(numbers),
        "highest": find_highest(numbers),
        "lowest": find_lowest(numbers),
        "even_numbers": find_even_numbers(numbers),
        "odd_numbers": find_odd_numbers(numbers)
    }


def main():
    user_input = input(
        "Enter numbers separated by spaces: "
    )

    if not user_input.strip():
        print("Please enter at least one number.")
        return

    try:
        numbers = [
            int(value) for value in user_input.split()
        ]
    except ValueError:
        print("Invalid input. Please enter whole numbers only.")
        return

    statistics = calculate_statistics(numbers)

    print("\n========== DATASET STATISTICS ==========")
    print("Numbers:", numbers)
    print("Count:", statistics["count"])
    print("Total:", statistics["total"])
    print("Average:", round(statistics["average"], 2))
    print("Highest:", statistics["highest"])
    print("Lowest:", statistics["lowest"])
    print("Even Numbers:", statistics["even_numbers"])
    print("Odd Numbers:", statistics["odd_numbers"])


main()


# ==========================================
# STEP-BY-STEP EXPLANATION
# ==========================================

# STEP 1:
# calculate_average() calculates the average of the numbers.
# It returns zero if the list is empty.

# STEP 2:
# find_highest() uses max() to find the largest number.

# STEP 3:
# find_lowest() uses min() to find the smallest number.

# STEP 4:
# find_even_numbers() selects numbers divisible by 2.

# STEP 5:
# find_odd_numbers() selects numbers not divisible by 2.

# STEP 6:
# calculate_statistics() calls the smaller functions.
# It collects their results in one dictionary.

# STEP 7:
# main() collects numbers from the user.

# STEP 8:
# strip() checks whether the input is empty.
# If it is empty, the program stops.

# STEP 9:
# split() separates the input into individual values.
# int() converts each value into an integer.

# STEP 10:
# try and except handle invalid number input.
# If conversion fails, the program displays an error
# instead of crashing with an unhandled ValueError.

# STEP 11:
# calculate_statistics() processes the number list.

# STEP 12:
# The program displays the returned statistics.

# IMPORTANT:
# This exercise combines reusable functions,
# lists, dictionaries, comprehensions, and error handling.
