# Snack Bar Inventory System

## Project Description

This project is a simple Python inventory management system for a snack bar. It uses a dictionary to store product information and allows users to add products, restock inventory, sell products, identify low-stock items, and calculate the total inventory value.

## Data Structure

The project uses a nested dictionary to organize inventory.

Each product is stored using its SKU as the key, with its name, quantity, and price stored in an inner dictionary.

This structure makes it easy to find, update, and manage products using their unique SKUs.

## Functions

- `add_product()` – Adds a new product to the inventory and prevents duplicate SKUs.
- `restock()` – Increases the quantity of an existing product.
- `sell()` – Reduces product quantity when a sale is made and prevents selling more than the available stock.
- `low_stock_report()` – Returns products with quantities below a specified threshold.
- `total_inventory_value()` – Calculates the total value of all products in stock.

## Testing

The project includes tests for:

- Adding new products.
- Preventing duplicate products.
- Restocking inventory.
- Rejecting invalid restock amounts.
- Selling products.
- Preventing overselling.
- Handling products that do not exist.
- Accepting products with a price of `0.00`.
- Calculating total inventory value.

## How to Run

1. Save your Python code in a file named `snack_bar.py`.
2. Open a terminal in the project folder.
3. Run:

   ```bash
   python snack_bar.py
   ```

## Technologies Used

- Dictionaries
- Functions
- Conditional statements
- Loops
- List comprehensions

## Author

Created as a Python programming practice project.
