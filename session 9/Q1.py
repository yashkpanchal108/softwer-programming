#<p>Create 'canteen_lambdas.py' with a list `menu` of 8 tuples for a fictional college canteen: (item name, price in ₹, is_veg True or False). Write one lambda that takes a menu tuple and returns a tuple of the item name in capitals and its price with 5% GST rounded to 2 decimals. Use `map()` with it and print the results. Hint: `map()` returns an iterator; wrap it in `list()` before printing.</p>


menu = [
    ("Pizza", 120, True),
    ("Burger", 80, True),
    ("Sandwich", 60, True),
    ("Pasta", 100, True),
    ("French Fries", 50, True),
    ("Veg Biryani", 90, True),
    ("Chicken Roll", 110, False),
    ("Cold Coffee", 70, True)
]

# Lambda function to convert name to uppercase
# and add 5% GST to the price
gst_menu = lambda item: (
    item[0].upper(),
    round(item[1] * 1.05, 2)
)

# Use map() and convert result into list
result = list(map(gst_menu, menu))

# Print results
print("Canteen Menu with 5 GST:")
print(result)
