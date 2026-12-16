# Create a Dog class
class Dog:

    def make_sound(self):
        print("Dog says: Woof!")


# Create a Cat class
class Cat:

    def make_sound(self):
        print("Cat says: Meow!")


# Create objects
dog1 = Dog()
cat1 = Cat()

# Call the same method on different objects
dog1.make_sound()
cat1.make_sound()


# Explanation:
# 1. Polymorphism means many forms.
# 2. Different classes can have methods with the same name.
# 3. Dog has a make_sound() method.
# 4. Cat also has a make_sound() method.
# 5. The Dog object produces a dog sound.
# 6. The Cat object produces a cat sound.
# 7. The same method name behaves differently depending on the object.
# 8. Polymorphism makes code more flexible and reusable.