def celsius_to_fahrenheit(celsius):
    return (celsius * 9 / 5) + 32


def fahrenheit_to_celsius(fahrenheit):
    return (fahrenheit - 32) * 5 / 9


print("UNIT CONVERTER")
print("1. Celsius to Fahrenheit")
print("2. Fahrenheit to Celsius")

choice = input("Choose an option: ")

if choice == "1":

    celsius = float(input("Enter Celsius: "))

    result = celsius_to_fahrenheit(celsius)

    print("Fahrenheit:", result)

elif choice == "2":

    fahrenheit = float(input("Enter Fahrenheit: "))

    result = fahrenheit_to_celsius(fahrenheit)

    print("Celsius:", result)

else:
    print("Invalid option.")


# STEP-BY-STEP EXPLANATION
#
# 1. We create a function to convert Celsius into Fahrenheit.
# 2. We create another function to convert Fahrenheit into Celsius.
# 3. We display two conversion options.
# 4. The user selects an option.
# 5. If the user chooses 1, we ask for Celsius.
# 6. We call celsius_to_fahrenheit() to perform the conversion.
# 7. If the user chooses 2, we ask for Fahrenheit.
# 8. We call fahrenheit_to_celsius() to perform the conversion.
# 9. If the user enters another option, we display an error message.