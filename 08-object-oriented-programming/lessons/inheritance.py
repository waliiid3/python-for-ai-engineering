# Create a parent class
class Animal:

    def __init__(self, name):
        self.name = name

    def eat(self):
        print(self.name, "is eating.")


# Create a child class
class Dog(Animal):

    def bark(self):
        print(self.name, "is barking.")


# Create an object from the Dog class
dog1 = Dog("Tommy")

# Use the inherited method
dog1.eat()

# Use the Dog class method
dog1.bark()


# Explanation:
# 1. Inheritance allows one class to reuse another class's code.
# 2. Animal is the parent class.
# 3. Dog is the child class.
# 4. class Dog(Animal) means Dog inherits from Animal.
# 5. The Dog class receives the methods and attributes of Animal.
# 6. Dog has access to the eat() method from Animal.
# 7. Dog also has its own bark() method.
# 8. dog1 is an object of the Dog class.
# 9. Inheritance helps reduce repeated code.