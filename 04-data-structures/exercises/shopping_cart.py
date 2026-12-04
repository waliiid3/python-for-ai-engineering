
cart = []

while True:
    print("\n1. Add product")
    print("2. View cart")
    print("3. Remove product")
    print("4. Calculate total")
    print("5. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        name = input("Product name: ")
        price = float(input("Product price: "))
        quantity = int(input("Quantity: "))

        if price < 0 or quantity <= 0:
            print("Enter a valid price and quantity.")
            continue

        product = {
            "name": name,
            "price": price,
            "quantity": quantity
        }

        cart.append(product)
        print("Product added successfully.")

    elif choice == "2":
        if not cart:
            print("Your cart is empty.")
        else:
            print("\n========== YOUR CART ==========")

            for product in cart:
                subtotal = product["price"] * product["quantity"]

                print(
                    f"{product['name']} | "
                    f"Price: {product['price']:.2f} | "
                    f"Quantity: {product['quantity']} | "
                    f"Subtotal: {subtotal:.2f}"
                )

    elif choice == "3":
        name = input("Enter product name to remove: ")
        original_length = len(cart)

        cart = [
            product for product in cart
            if product["name"].lower() != name.lower()
        ]

        if len(cart) < original_length:
            print("Product removed.")
        else:
            print("Product not found.")

    elif choice == "4":
        total = sum(
            product["price"] * product["quantity"]
            for product in cart
        )

        print(f"Cart Total: {total:.2f}")

    elif choice == "5":
        print("Thank you for shopping!")
        break

    else:
        print("Invalid option. Try again.")


"""
==========================================
STEP-BY-STEP EXPLANATION
==========================================

STEP 1:
cart = []

Creates an empty list.
We will store product dictionaries inside this list.


STEP 2:
while True:

Creates a loop that keeps running until the program
encounters a break statement.


STEP 3:
The menu displays five available operations.
input() collects the user's selected option.


STEP 4:
if and elif check which option the user selected.


STEP 5:
When the user selects option 1, the program collects
the product name, price, and quantity.

float() converts the price into a decimal.
int() converts the quantity into an integer.


STEP 6:
The program checks whether the price is negative
or the quantity is zero or negative.

continue skips the remaining loop body and
starts the next iteration.


STEP 7:
A product dictionary is created with three keys:
name, price, and quantity.

append() adds this dictionary to the cart list.


STEP 8:
When option 2 is selected, the program checks
whether the cart is empty.

not cart is True when the list is empty.


STEP 9:
If the cart contains products, a for loop
iterates through each product dictionary.

The subtotal is calculated by multiplying
price by quantity.


STEP 10:
When option 3 is selected, the program asks
which product should be removed.

len(cart) stores the original number of products.


STEP 11:
List comprehension creates a new cart list.

It keeps products whose names do not match
the entered product name.

lower() makes the comparison case-insensitive.

Every matching product is removed.


STEP 12:
The program compares the new cart length
with the original cart length.

A smaller length means at least one product
was removed.


STEP 13:
When option 4 is selected, sum() calculates
the total cost of all products.

Each product contributes price multiplied by quantity.


STEP 14:
When option 5 is selected, break terminates
the while loop and ends the shopping program.


IMPORTANT CONCEPT:
This exercise uses a list of dictionaries.

It also demonstrates loops, conditionals,
list comprehension, and dictionary access.
"""
