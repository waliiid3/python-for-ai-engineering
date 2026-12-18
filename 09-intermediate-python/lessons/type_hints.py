# Create a function with type hints
def calculate_total(price: float, quantity: int) -> float:
    total = price * quantity
    return total


# Create a function that returns a greeting
def create_greeting(name: str) -> str:
    return "Hello, " + name


# Call the functions
total = calculate_total(25.5, 4)
greeting = create_greeting("Rahim")

print("Total:", total)
print(greeting)


# Explanation:
# 1. Type hints describe the expected types of function values.
# 2. price: float suggests that price should be a decimal number.
# 3. quantity: int suggests that quantity should be an integer.
# 4. -> float suggests that the function returns a float.
# 5. name: str suggests that name should be a string.
# 6. -> str suggests that the greeting function returns a string.
# 7. Type hints make code easier to understand.
# 8. Python does not automatically enforce these type hints at runtime.
# 9. Tools such as type checkers can help identify type-related mistakes.