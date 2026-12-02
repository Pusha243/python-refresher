# Bill Splitter

## Description

This Bill Splitter is a beginner-freindly Python project that calculates how much each person owes when splitting a bill.

The program takes the total bill amount, number of people, and tip percentage as inputs. It calculates the tip, adds it to the original bill, and divides the final amount evenly among everyone.

## Features

- Accepts a total bill amount.
- Accepts the number of people splitting the bill.
- Calculates the tip amount.
- Accepts tip percentages in decimal or whole-number format.
- Calculates each person's share.
- Handles negative bills.
- Checks for zero or negative people.
- Checks for negative tips and tips exceeding 100%.
- Displays results rounded to two decimal places.

## Technologies Used

- Python 3.14.2
- Visual Studio Code
- Git and GitHub

## How to Run

1. Make sure latest Python version is installed.
2. Clone or download this repository.
3. Open the project folder in Visual Studio Code.
4. Open the terminal.
5. Run the following command:

```bash
python bill_splitter.py
```

1. Follow the prompts to enter the bill amount, number of people, and tip percentage.

## Example

**Input:**

- Total bill: $100
- Number of people: 2
- Tip percentage: 18%

**Output:**

```text
BILL SPLITTER RESULTS

Original bill: $100.00
Tip amount: $18.00
Total with tip: $118.00
Number of people: 2
Each person owes: $59.00
```

## Assumptions

- The bill is split evenly among everyone.
- The number of people must be at least one.
- Negative bill amounts are not accepted.
- Tip percentages can be entered as whole numbers (18) or decimals (0.18).
- The maximum accepted tip is 100%.
- All monetary results are displayed to two decimal places.

## What I Learned

Through this project, I practiced:

- Variables and data types.
- User input using input().
- Type conversion using int() and float().
- Arithmetic operations. (Barely lmao)
- Conditional statements (if, elif, else).
- Handling edge cases. (Somewhat)
- Debugging NameError issues.
