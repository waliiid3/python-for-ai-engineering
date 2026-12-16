from abc import ABC, abstractmethod


# Create an abstract parent class
class Payment(ABC):

    @abstractmethod
    def pay(self, amount):
        pass


# Create a child class
class CreditCardPayment(Payment):

    def pay(self, amount):
        print("Paid", amount, "using credit card.")


# Create another child class
class MobilePayment(Payment):

    def pay(self, amount):
        print("Paid", amount, "using mobile payment.")


# Create objects from the child classes
payment1 = CreditCardPayment()
payment2 = MobilePayment()

# Process payments
payment1.pay(1000)
payment2.pay(500)


# Explanation:
# 1. Abstraction means hiding implementation details and showing
#    the essential features of an object.
# 2. ABC is used to create an abstract base class.
# 3. abstractmethod marks a method that child classes must implement.
# 4. Payment is the abstract parent class.
# 5. pay() is an abstract method.
# 6. pass means the method has no implementation in the parent class.
# 7. CreditCardPayment inherits from Payment.
# 8. MobilePayment also inherits from Payment.
# 9. Both child classes provide their own implementation of pay().
# 10. We create objects from the child classes, not the abstract class.
# 11. Abstraction helps establish a common structure for related classes.