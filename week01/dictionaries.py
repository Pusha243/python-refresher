products = { 
    'Laptop': 500.00,
    'Headphones': 57.00,
    '60-inch Monitor': 650.00,
    'USB stick': 32.00,
    "Webcam": 79.99
}

most_expensive = max(products, key=products.get)

print(f'Most expensive product: {most_expensive} (${products[most_expensive]:.2f})')