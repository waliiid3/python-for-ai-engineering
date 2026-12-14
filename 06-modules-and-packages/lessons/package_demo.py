from geometry import circle_area
from geometry import rectangle_area

print("Circle Area:", circle_area(5))

print("Rectangle Area:", rectangle_area(10, 5))


# STEP-BY-STEP EXPLANATION
#
# 1. geometry is a package containing multiple Python files.
# 2. We import circle_area() from the geometry package.
# 3. We also import rectangle_area() from the geometry package.
# 4. circle_area(5) calculates the area of a circle with radius 5.
# 5. rectangle_area(10, 5) calculates the area of a rectangle.
# 6. We print both results.
# 7. The __init__.py file makes these functions available directly
#    from the geometry package.