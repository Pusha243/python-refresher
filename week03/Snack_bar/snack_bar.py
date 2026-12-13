# Snack Bar Inventory


# Create Snack Bar Inventory


inventory = {

    'SKU001': {

        'name': 'Oreos Ice-cream',

        'qty': 12,

        'price': 3.25

    },


    'SKU002': {

        'name': 'Tortilla Chips',

        'qty': 15,

        'price': 2.75

    },


    'SKU003': {

        'name': 'Fruit Snacks',

        'qty': 40,

        'price': 1.58

    }

}


# print(inventory['SKU001']['price'])


# for key, value in inventory.items():

#     print(key, value)
    

# Step 1: ADD PRODUCT

def add_product(inventory, sku, name, qty, price):

    if sku in inventory:

        print("Product already exists")


    else:

        inventory[sku] = {
            'name': name,
            'qty': qty,
            'price': price
        }

        if qty < 0:
            print('Invalid quantity')
            return inventory
        
        if price < 0:
            print("Invalid price")
            return inventory
     

    return inventory



# Step 2: RESTOCK PRODUCT

def restock(inventory, sku, amount):

    if amount <= 0:
        print("Invalid restock amount")
        return inventory

    if sku in inventory:
        inventory[sku]['qty'] += amount

    else:
        print("Product not found")

    return inventory



# Step 3: SELL PRODUCT
def sell(inventory, sku, amount):

    if sku not in inventory:
        print('Product not found')
        return inventory
    
    if amount < 1: 
        print('Invalid number: amount cannot be less than 1')
        return inventory

    if amount > inventory[sku]['qty']:
        print(f'Value Error: Only {inventory[sku]["qty"]} left')
        return inventory
    
    inventory[sku]['qty'] -= amount
    return inventory


test_inventory = {
    sku: product.copy()
    for sku, product in inventory.items()
}


# STEP 4: LOW STOCK REPORT
low_stock = [
    sku
    for sku, product in inventory.items()
    if product['qty'] < 10
]

def low_stock_report(inventory, threshold=10):
    return[name for name, product in inventory.items()
     if product['qty'] < threshold]


# STEP 5: TOTAL INVENTORY VALUE
def total_inventory_value(inventory):
    # return sum(
    #     product['qty'] * product['price']
    #     for product in inventory.values()
    # )
    total = 0
    for product in inventory.values():
        total += product['qty'] * product['price']
    return total

# print(total_inventory_value(inventory)) 
# total = total_inventory_value(inventory)
# print(f"Total value: ${total:.2f}")

add_product(inventory, 'SKU004', 'Goldfish Crackers', 24, 11.19 )

add_product(inventory, 'SKU005', 'Free Water', 0, 0.00)
print(inventory['SKU005'])

# print('Before restocking:')
# print(inventory['SKU005'])

# restock(inventory, 'SKU005', 5)
# print('After restocking:')
# print(inventory['SKU005'])

# print("Attempting to sell units:")
# sell(inventory, 'SKU005', 8)

# print("Inventory after attempted sale:")
# print(inventory['SKU005'])

# print('Testing unknown product:')
# sell(inventory, 'SKU099', 10)

print("\nTOTAL INVENTORY VALUE:")
print(total_inventory_value(inventory))


print("\n==== FINAL INVENTORY ====")

for sku, product in inventory.items():
    print(
        sku,
        product['name'],
        'Quantity:', product['qty'],
        f"Price: ${product['price']:.2f}"
    )




