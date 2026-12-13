"""
Exercise 03: List and dict comprehensions

Goal:
    Practice comprehensions by extracting data from a list of products.

Tasks:
    1. A list with the names of all products.
    2. A list with the names of products that cost more than 500.
    3. A list of (name, price) tuples with a 10% discount applied.
    4. A dict mapping each product name to its price.

Concepts: list comprehension with and without a filter, tuples inside a
comprehension, dict comprehension, round() to avoid float precision issues.

Expected output:
    ['Keyboard', 'Monitor', 'Mouse', 'TV', 'Chair']
    ['Monitor', 'TV', 'Chair']
    [('Keyboard', 225.0), ('Monitor', 1080.0), ('Mouse', 108.0), ('TV', 2520.0), ('Chair', 810.0)]
    {'Keyboard': 250, 'Monitor': 1200, 'Mouse': 120, 'TV': 2800, 'Chair': 900}
"""

DISCOUNT = 0.10

products = [
    {"name": "Keyboard", "price": 250, "category": "peripheral"},
    {"name": "Monitor", "price": 1200, "category": "display"},
    {"name": "Mouse", "price": 120, "category": "peripheral"},
    {"name": "TV", "price": 2800, "category": "display"},
    {"name": "Chair", "price": 900, "category": "furniture"},
]

# 1. Names of all products
names = [product["name"] for product in products]

# 2. Names of products that cost more than 500
expensive = [product["name"] for product in products if product["price"] > 500]

# 3. Tuples of (name, price with a 10% discount)
discounted = [
    (product["name"], round(product["price"] * (1 - DISCOUNT), 2))
    for product in products
]

# 4. Dict of {name: price}
price_by_name = {product["name"]: product["price"] for product in products}

print(names)
print(expensive)
print(discounted)
print(price_by_name)
