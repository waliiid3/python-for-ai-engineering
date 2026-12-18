# Create a decorator
def show_message(function):

    # Create a wrapper function
    def wrapper():
        print("Starting function...")

        # Call the original function
        function()

        print("Function finished.")

    return wrapper


# Apply the decorator
@show_message
def greet():
    print("Hello! Welcome to Python.")


# Call the decorated function
greet()


# Explanation:
# 1. A decorator is a function that adds behavior to another function.
# 2. show_message() receives another function as an argument.
# 3. wrapper() contains the additional behavior.
# 4. function() calls the original function.
# 5. return wrapper gives back the new function.
# 6. @show_message applies the decorator to greet().
# 7. Calling greet() actually runs the wrapper function.
# 8. The wrapper displays a message before and after greet().
# 9. Decorators are commonly used for logging, timing, and access control.