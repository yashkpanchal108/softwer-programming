#<p>Add a lambda to 'canteen_lambdas.py' that is `True` only for vegetarian items priced at ₹60 or less. Use it with `filter()` on `menu` and print the items that remain. Make sure at least 3 items pass and at least 3 fail the test. Hint: `filter()` also returns an iterator, so convert it with `list()`.</p>

menu = [
    {"name": "Dosa", "price": 50, "vegetarian": True},
    {"name": "Idli", "price": 40, "vegetarian": True},
    {"name": "Sandwich", "price": 60, "vegetarian": True},
    {"name": "Paneer Pizza", "price": 120, "vegetarian": True},
    {"name": "Burger", "price": 80, "vegetarian": False},
    {"name": "Chicken Roll", "price": 90, "vegetarian": False}
]

# Lambda for vegetarian items priced at ₹60 or less
check_item = lambda item: item["vegetarian"] and item["price"] <= 60

# Use filter()
result = list(filter(check_item, menu))

print("Vegetarian Items Under ₹60:")
for item in result:
    print(item)

