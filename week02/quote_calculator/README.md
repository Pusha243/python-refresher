# Print Customer Quote Calculator

## 1. Project Description

The Customer Quote Calculator is a Python program designed to helps calculate customer orders accurately.

The program accepts a list of printing items, their prices, and quantities. It calculates the subtotal, applies the correct customer discount, calculates tax and shipping, and prints an itemized customer quote.

## 2. Features

- Calculates the subtotal of customer orders.
- Applies discounts based on customer type.
- Calculates 10% sales tax.
- Provides free shipping on orders over $75.
- Charges $6 shipping on orders of $75 or less.
- Formats prices with a dollar sign and two decimal places.
- Prints a readable, itemized customer quote.

## 3. Customer Discount Table

| Customer Type | Discount |
| --- | ---: |
| Retail | 0% |
| Wholesale | 15% |

## 4. Shipping Rules

- Orders over $75 receive free shipping.
- Orders of $75 or less pay $6 shipping.
- Empty orders have no shipping charge.

## 5. Tax Rules

The calculator uses a 10% tax rate.

Tax is calculated after the customer discount.

## 6. Python Functions

The program uses separate functions to organize its calculations.

| Function | Purpose |
| --- | --- |
| `subtotal(items)` | Calculates the total cost of all items. |
| `discount_rate(customer_type)` | Finds the customer's discount percentage. |
| `tax(amount)` | Calculates the tax amount. |
| `total(amount, customer_type)` | Calculates the final customer payment. |
| `shipping(amount)` | Calculates the shipping charge. |
| `format_money(amount)` | Formats money for display. |
| `print_quote(items, customer_type)` | Prints the itemized customer quote. |

## 7. How to Run the Program

1. Open the project folder.
1. Open your terminal.
1. Run the following command:

```bash
python customer_quote.py
```

1. The program will calculate and display the customer quote.

## 8. Worked Quote Example

A wholesale customer orders:

| Item | Price | Quantity | Item Total |
| --- | ---: | ---: | ---: |
| Flyers | $0.10 | 500 | $50.00 |
| Posters | $2.50 | 10 | $25.00 |
| Business Cards | $0.05 | 200 | $10.00 |
| **Subtotal** | | | **$85.00** |

### Final Quote Calculation

| Description | Amount |
| --- | ---: |
| Subtotal | $85.00 |
| Wholesale discount (15%) | -$12.75 |
| Discounted subtotal | $72.25 |
| Tax (10%) | +$7.23 |
| Shipping | $0.00 |
| **Final Customer Total** | **$79.48** |

## 9. Testing

The program is tested using the following situations:

- Empty customer order.
- One-item order.
- Order exactly at the $75 shipping boundary.
- Retail customer discount.
- Wholesale customer discount.
- Tax calculation.
- Money formatting.
- Individual function tests before connecting the functions.

## 10. Project Assumptions

- All prices are entered in dollars.
- Retail customers receive no discount.
- Wholesale customers receive a 15% discount.
- Tax is 10% and is calculated after the discount.
- Shipping is calculated using the original subtotal.
- Orders over $75 qualify for free shipping.
- An empty order has a total of $0.00.

## 11. What I Learned

Through this project, I learned how to:

- Create and use Python functions with `def`.
- Use dictionaries to store customer discount rates.
- Work with lists and tuples.
- Calculate subtotals, discounts, taxes, and final totals.
- Test individual functions before connecting them.
- Test edge cases.
- Format money using Python f-strings.

## 12. Project Goal

The goal of this project is to reduce manual calculation errors and help the print shop provide accurate, consistent, and easy-to-read customer quotes.
