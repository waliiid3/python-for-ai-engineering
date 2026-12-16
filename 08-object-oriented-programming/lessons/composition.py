# Create an Engine class
class Engine:

    def start(self):
        print("Engine started.")


# Create a Car class
class Car:

    def __init__(self):
        # A Car object contains an Engine object
        self.engine = Engine()

    def start_car(self):
        self.engine.start()
        print("Car is ready to drive.")


# Create a Car object
car1 = Car()

# Start the car
car1.start_car()


# Explanation:
# 1. Composition means building a class using objects of other classes.
# 2. Engine is a separate class.
# 3. Car is another class.
# 4. The Car class creates an Engine object inside its constructor.
# 5. self.engine stores the Engine object.
# 6. start_car() calls the start() method of the Engine object.
# 7. A Car has an Engine.
# 8. Composition helps divide a large application into smaller parts.