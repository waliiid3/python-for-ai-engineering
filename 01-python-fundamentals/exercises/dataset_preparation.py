
"""
====================================================
             AI DATASET PREPARATION
====================================================

Objective:
Convert raw string data into appropriate Python
data types for further processing.

Topics Covered:
- String to Integer Conversion
- String to Float Conversion
- String to Boolean Conversion
- type()
- Explicit Comparison

====================================================
"""


sample_id = "5001"
age = "25"
temperature = "36.7"
is_active = "True"


sample_id = int(sample_id)
age = int(age)
temperature = float(temperature)
is_active = is_active == "True"



print("========== CONVERTED DATASET ==========")

print("Sample ID:", sample_id)
print("Age:", age)
print("Temperature:", temperature)
print("Active Status:", is_active)




print("\n========== DATA TYPE INFORMATION ==========")

print("Sample ID:", type(sample_id))
print("Age:", type(age))
print("Temperature:", type(temperature))
print("Active Status:", type(is_active))



