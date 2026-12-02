name = "John"
amount = 150
percentage = 0.15

print(f"Hello, {name}!")
print(f"{name} has ${amount:,.3f} dollars in his pocket")
print(f"{name} in in the {percentage:.1%} of passing grades for the test")

name, amount, rate = 'David', 1400.7, 0.2725
print(f"{name} owes ${amount:,.2f}")
print(f"Tax rate: {rate:.2%}")
print(f"{'Item':<10}{'Qty':>5}")
print(f"{'Pen':<10}{12:>5}")
