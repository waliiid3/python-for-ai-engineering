# Create a parent class
class Shape:

    def calculate_area(self):
        pass


# Create a Circle class
class Circle(Shape):

    def __init__(self, radius):
        self.radius = radius

    def calculate_area(self):
        area = 3.1416 * self.radius * self.radius
        return area


# Create a Rectangle class
class Rectangle(Shape):

    def __init__(self, length, width):
        self.length = length
        self.width = width

    def calculate_area(self):
        area = self.length * self.width
        return area


# Create a Triangle class
class Triangle(Shape):

    def __init__(self, base, height):
        self.base = base
        self.height = height

    def calculate_area(self):
        area = 0.5 * self.base * self.height
        return area


# Create shape objects
circle = Circle(5)
rectangle = Rectangle(10, 5)
triangle = Triangle(8, 6)

# Store the objects in a list
shapes = [circle, rectangle, triangle]

# Calculate and display each shape's area
for shape in shapes:
    print("Area:", shape.calculate_area())


# Explanation:
# 1. Shape is the parent class.
# 2. Circle, Rectangle, and Triangle inherit from Shape.
# 3. Each child class has its own attributes.
# 4. Circle stores its radius.
# 5. Rectangle stores its length and width.
# 6. Triangle stores its base and height.
# 7. Each class implements calculate_area().
# 8. Circle calculates its area using pi * radius * radius.
# 9. Rectangle calculates its area using length * width.
# 10. Triangle calculates its area using 0.5 * base * height.
# 11. We create an object for each shape.
# 12. The shapes list stores all three objects.
# 13. The for loop processes each object in the list.
# 14. Each object calls its own calculate_area() method.
# 15. The same method name produces different calculations.
# 16. This demonstrates polymorphism and inheritance.