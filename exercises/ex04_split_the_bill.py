"""
Exercise 04: Split the bill

Goal:
    A command-line tool that splits a restaurant bill among a group of people.

Requirements:
    - Ask for the restaurant name and show it cleaned up
      (no leading/trailing spaces, each word capitalized).
    - Ask for the bill total and the number of people.
    - Add a 10% service fee and calculate the price per person (2 decimals).
    - Classify the price per person:
        up to 55 (inclusive)    -> "cheap"
        above 55 and up to 120  -> "fair"
        above 120               -> "expensive"

Concepts: input() and type conversion, string methods, f-strings,
if/elif/else, rounding before comparing floats.

Example:
    Restaurant name:   golden DRAGON  
    Bill total: 347.80
    Number of people: 3
    Restaurant: Golden Dragon
    Total with service fee: 382.58
    Per person: 127.53 (expensive)

Known limitations (to be handled with try/except later):
    - 0 people raises ZeroDivisionError.
    - A decimal comma (e.g. "36,50") raises ValueError.
"""

SERVICE_FEE = 0.10

restaurant_name = input("Restaurant name: ").strip().title()
total_price = float(input("Bill total: "))
people_count = int(input("Number of people: "))

total_with_fee = round(total_price * (1 + SERVICE_FEE), 2)
price_per_person = round(total_with_fee / people_count, 2)

if price_per_person <= 55:
    category = "cheap"
elif price_per_person <= 120:
    category = "fair"
else:
    category = "expensive"

print(f"Restaurant: {restaurant_name}")
print(f"Total with service fee: {total_with_fee}")
print(f"Per person: {price_per_person} ({category})")
