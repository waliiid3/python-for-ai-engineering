# Create product and sales lists
products = ["Laptop", "Mouse", "Keyboard", "Monitor"]
sales = [50000, 2000, 3500, 15000]

# Create a dictionary using zip()
sales_report = {
    product: amount
    for product, amount in zip(products, sales)
}

# Calculate total sales
total_sales = sum(sales)

# Find the highest-selling product
highest_product = max(
    sales_report,
    key=sales_report.get
)

# Display the report
print("Sales Report:")

for product, amount in sales_report.items():
    print(product, ":", amount)

print("Total Sales:", total_sales)

print(
    "Highest Selling Product:",
    highest_product,
    "-",
    sales_report[highest_product]
)


# Explanation:
# 1. products stores the names of products.
# 2. sales stores the sales amount for each product.
# 3. zip() combines each product with its corresponding sales amount.
# 4. The dictionary comprehension creates a sales dictionary.
# 5. Each product becomes a dictionary key.
# 6. Each sales amount becomes the value of that key.
# 7. sum() calculates the total of all sales amounts.
# 8. max() finds the item with the highest value.
# 9. key=sales_report.get tells max() to compare dictionary values.
# 10. sales_report.items() returns the dictionary's key-value pairs.
# 11. The for loop displays each product and its sales.
# 12. This exercise combines zip(), dictionaries, comprehensions,
#     loops, and built-in functions.