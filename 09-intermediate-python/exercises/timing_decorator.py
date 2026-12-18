import time


# Create a timing decorator
def calculate_execution_time(function):

    # Create a wrapper function
    def wrapper(*args, **kwargs):

        # Record the starting time
        start_time = time.time()

        # Execute the original function
        result = function(*args, **kwargs)

        # Record the ending time
        end_time = time.time()

        # Calculate execution time
        execution_time = end_time - start_time

        print("Execution Time:", execution_time, "seconds")

        return result

    return wrapper


# Apply the decorator
@calculate_execution_time
def calculate_sum(limit):
    total = 0

    for number in range(1, limit + 1):
        total = total + number

    return total


# Call the decorated function
result = calculate_sum(1000000)

print("Total:", result)


# Explanation:
# 1. time is a Python module used for time-related operations.
# 2. calculate_execution_time() is a decorator.
# 3. The decorator receives another function as an argument.
# 4. wrapper() adds timing functionality around the original function.
# 5. *args allows the wrapper to receive positional arguments.
# 6. **kwargs allows the wrapper to receive keyword arguments.
# 7. time.time() records the current time.
# 8. start_time stores the time before the function runs.
# 9. function(*args, **kwargs) executes the original function.
# 10. end_time stores the time after the function finishes.
# 11. Subtracting start_time from end_time gives the elapsed time.
# 12. result stores the original function's returned value.
# 13. return result allows the decorated function to preserve its result.
# 14. @calculate_execution_time applies the decorator to calculate_sum().
# 15. This technique is useful for measuring the execution time
#     of functions in Python applications.