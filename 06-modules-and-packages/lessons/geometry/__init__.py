from .circle import circle_area
from .rectangle import rectangle_area


# STEP-BY-STEP EXPLANATION
#
# 1. __init__.py helps Python treat this folder as a package.
# 2. The dot before circle means circle.py is inside this package.
# 3. We import circle_area() from circle.py.
# 4. We import rectangle_area() from rectangle.py.
# 5. This lets us import both functions directly from geometry.