"""
Exercise 02: Average price by category

Goal:
    Given a list of products, calculate the average price of each category.

Requirements:
    - Group the product prices by category.
    - Return a list of (category, average_price) tuples,
      sorted from the most expensive category to the cheapest.

Concepts: grouping with collections.defaultdict, tuples, sorted with a key.

Expected output:
    [('display', 2000.0), ('furniture', 900.0), ('peripheral', 185.0)]
"""

from collections import defaultdict


def average_price_by_category(products: list[dict]) -> list[tuple[str, float]]:
    prices_by_category: defaultdict[str, list[float]] = defaultdict(list)

    for product in products:
        prices_by_category[product["category"]].append(product["price"])

    averages = [
        (category, sum(prices) / len(prices))
        for category, prices in prices_by_category.items()
    ]

    return sorted(averages, key=lambda item: item[1], reverse=True)


products = [
    {"name": "Keyboard", "price": 250, "category": "peripheral"},
    {"name": "Monitor", "price": 1200, "category": "display"},
    {"name": "Mouse", "price": 120, "category": "peripheral"},
    {"name": "TV", "price": 2800, "category": "display"},
    {"name": "Chair", "price": 900, "category": "furniture"},
]

print(average_price_by_category(products))
