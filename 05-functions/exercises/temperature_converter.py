def celsius_to_fahrenheit(celsius):
    return (celsius * 9 / 5) + 32


def fahrenheit_to_celsius(fahrenheit):
    return (fahrenheit - 32) * 5 / 9


def celsius_to_kelvin(celsius):
    return celsius + 273.15


def temperature_converter():
    print("========== TEMPERATURE CONVERTER ==========")
    print("1. Celsius to Fahrenheit")
    print("2. Fahrenheit to Celsius")
    print("3. Celsius to Kelvin")

    choice = input("Choose an option: ")

    temperature = float(input("Enter temperature: "))

    if choice == "1":
        result = celsius_to_fahrenheit(temperature)
        print(f"Temperature: {result:.2f} °F")

    elif choice == "2":
        result = fahrenheit_to_celsius(temperature)
        print(f"Temperature: {result:.2f} °C")

    elif choice == "3":
        result = celsius_to_kelvin(temperature)
        print(f"Temperature: {result:.2f} K")

    else:
        print("Invalid option.")


temperature_converter()


# ==========================================
# STEP-BY-STEP EXPLANATION
# ==========================================

# STEP 1:
# Three conversion functions are defined.
# Each function handles one temperature conversion.

# STEP 2:
# Each function applies its respective conversion formula.

# STEP 3:
# Each function returns the converted temperature.

# STEP 4:
# temperature_converter() displays the available conversions.

# STEP 5:
# The user selects a conversion and enters a temperature.

# STEP 6:
# Conditional statements select the correct conversion function.

# STEP 7:
# The returned result is stored in result.

# STEP 8:
# :.2f displays the result with two decimal places.

# IMPORTANT:
# Each conversion is isolated in a reusable function.
