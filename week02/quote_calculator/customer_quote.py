# PROJECT CUSTOMER QUOTES
discount_tiers = {
    'retail': 0,
    'wholesale': 0.15
}


 # Calculate subtotal
def subtotal(items):
    result = 0

    for item, price, quantity in items:
        result = result + (price * quantity)
    
    return result

# print(subtotal([('flyers', 0.10, 500)]))

# print(subtotal([('posters', 0.10, 20),
# ('Business cards', 2.00, 50)]))

# print(subtotal([]))



# Calculate discount rate
def discount_rate(customer_type):
   return discount_tiers[customer_type]

# print(discount_rate("retail"))
# print(discount_rate('wholesale'))
# print(discount_rate('preminum'))


# print(discount_rate(80))

# print(discount_rate(150))

# print(discount_rate(200))


# Calculate tax
def tax(amount):
    tax_rate = 0.10
    return amount * tax_rate

# print(tax(100))
# print(tax(500))
# print(tax(60))

# print(tax(100))
# print(tax(95))

# Extra: Calculate shipping cost
def shipping(amount):
    if amount == 0:
        return 0
    elif amount > 75:
        return 0
    else:
        return 6



# Calculate total
def total(amount, customer_type):
    rate = discount_rate(customer_type)
    discount = amount * rate
    discounted_amount = amount - discount
    tax_amount = tax(discounted_amount)
    shipping_amount = shipping(amount)
    final_total = discounted_amount + tax_amount + shipping_amount

    return final_total


# print(total(100, 'wholesale'))
# print(total(200, 'preminum'))
# print(total(40, 'retail'))



# Extra: Format The Dinero(Money)
def format_money(amount):
    return f"${amount:.2f}"



# Print Quote
def print_quote(items, customer_type):
    print("\n======== CUSTOMER QUOTE ========")

    print(f"Customer type: {customer_type.title()}")

    for item, price, quantity in items:

        item_total = price * quantity

        print(item, quantity,
        format_money(price),
        format_money(item_total))

        # Calculate the amounts
        order_subtotal = subtotal(items)
        rate = discount_rate(customer_type)
        discount_amount = order_subtotal * rate
        discounted_amount = order_subtotal - discount_amount
        tax_amount = tax(discounted_amount)
        shipping_amount = shipping(order_subtotal)
        final_total = discounted_amount + tax_amount + shipping_amount

        print(f"Discounted Amount: {format_money(discounted_amount)}")
        print(f"Subtotal: {format_money(order_subtotal)}")
        print(f"Discount: {format_money(discount_amount)}")
        print(f"Tax: {format_money(tax_amount)}")
        print(f"Shipping: {format_money(shipping_amount)}")
        print("----------------------------------------------------")
        print(f"FINAL TOTAL: {format_money(final_total)}")
        print("=====================================================")

items = [
    ('flyers', 0.10, 500),
    ('posters', 2.50, 10),
    ('Business cards', 0.05, 200)
]

print_quote(items, 'wholesale')

# empty_order = []
# print(subtotal(empty_order))
# print(f"{total(subtotal(empty_order), 'retail' )}")

# one_item = [
#     ('Flyers', 0.10, 100)
# ]

# print(subtotal(one_item))
# print(f"{total(subtotal(one_item), 'retail')}")

# boundary_order = [
#     ("Posters", 2.50, 30)
# ]

# print(subtotal(boundary_order))
# print(f"{total(subtotal(boundary_order), 'retail')}")


