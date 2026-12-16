# Create a BankAccount class
class BankAccount:

    def __init__(self, owner, balance):
        self.owner = owner

        # Use a double underscore for a name-mangled attribute
        self.__balance = balance

    # Get the current balance
    def get_balance(self):
        return self.__balance

    # Deposit money
    def deposit(self, amount):
        if amount > 0:
            self.__balance = self.__balance + amount
            print("Deposit successful.")
        else:
            print("Amount must be greater than zero.")


# Create an account
account1 = BankAccount("Rahim", 1000)

# Deposit money
account1.deposit(500)

# Access the balance through a method
print("Current Balance:", account1.get_balance())


# Explanation:
# 1. Encapsulation means keeping data and related methods together.
# 2. It also means controlling how an object's data is accessed or changed.
# 3. __balance uses a double underscore.
# 4. Python applies name mangling to double-underscore attributes.
# 5. This makes direct access using account1.__balance unavailable normally.
# 6. get_balance() provides a controlled way to read the balance.
# 7. deposit() provides a controlled way to update the balance.
# 8. The deposit method checks that the amount is greater than zero.
# 9. This helps prevent invalid changes to the account balance.
# 10. A double underscore does not make an attribute completely private;
#     it mainly helps prevent accidental direct access.