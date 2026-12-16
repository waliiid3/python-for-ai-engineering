# Create a BankAccount class
class BankAccount:

    def __init__(self, owner, balance):
        self.owner = owner
        self.__balance = balance

    # Deposit money into the account
    def deposit(self, amount):
        if amount > 0:
            self.__balance = self.__balance + amount
            print("Deposit successful.")
        else:
            print("Invalid deposit amount.")

    # Withdraw money from the account
    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid withdrawal amount.")

        elif amount > self.__balance:
            print("Insufficient balance.")

        else:
            self.__balance = self.__balance - amount
            print("Withdrawal successful.")

    # Display account information
    def display_account(self):
        print("Account Owner:", self.owner)
        print("Account Balance:", self.__balance)


# Create a bank account
account1 = BankAccount("Rahim", 5000)

# Perform transactions
account1.deposit(2000)
account1.withdraw(1500)

# Display account information
account1.display_account()


# Explanation:
# 1. BankAccount is a class representing a bank account.
# 2. __init__() initializes the account owner and starting balance.
# 3. self.owner stores the account owner's name.
# 4. self.__balance stores the balance using a double underscore.
# 5. deposit() adds money to the account.
# 6. The deposit method checks whether the amount is positive.
# 7. withdraw() removes money from the account.
# 8. The withdrawal method checks whether the amount is valid.
# 9. It also checks whether the account has enough money.
# 10. display_account() displays the account information.
# 11. account1 creates an object of the BankAccount class.
# 12. We use methods to perform operations on the account.
# 13. This exercise demonstrates classes, objects, constructors,
#     methods, and encapsulation.