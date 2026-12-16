# Create a BankAccount class
class BankAccount:

    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    # Method to deposit money
    def deposit(self, amount):
        self.balance = self.balance + amount

    # Method to withdraw money
    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance = self.balance - amount
        else:
            print("Insufficient balance.")

    # Method to display account information
    def display_balance(self):
        print("Account Owner:", self.owner)
        print("Balance:", self.balance)


# Create an account
account1 = BankAccount("Rahim", 1000)

# Perform account operations
account1.deposit(500)
account1.withdraw(200)

# Display the final balance
account1.display_balance()


# Explanation:
# 1. A method is a function that belongs to a class.
# 2. deposit() adds money to the account balance.
# 3. withdraw() removes money from the account balance.
# 4. display_balance() displays the account information.
# 5. self.balance accesses the balance of the current object.
# 6. account1.deposit(500) deposits 500 into the account.
# 7. account1.withdraw(200) withdraws 200 from the account.
# 8. Methods allow objects to perform actions using their own data.