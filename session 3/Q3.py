#<p>Add a 'Top 3 costliest items' section to 'kirana_bill.py'. Combine `line_totals` and `items` with `zip()` into a list of (amount, name) tuples, order it from highest to lowest with `sorted()` and `reverse=True`, and print the first three. Hint: Tuples are compared from the first element, so the amount must come first. Constraint: Do not use the `key` argument.</p>

# Kirana Shop Billing System

items = [
    "Rice",
    "Wheat",
    "Sugar",
    "Milk",
    "Oil",
    "Salt",
    "Tea",
    "Biscuits"
]

prices = [
    49.5,
    42.75,
    45.0,
    30.0,
    112.75,
    20.0,
    85.5,
    25.0
]

qty = [2, 3, 1, 4, 2, 1, 2, 5]

# GST Rate
gst_rate = 5

# Create line totals list
line_totals = []

total = 0
total_gst = 0

print("========== KIRANA SHOP BILL ==========")

for item, price, quantity in zip(items, prices, qty):

    amount = price * quantity

    gst = amount * gst_rate / 100

    gst_amount = round(amount + gst, 2)

    line_totals.append(gst_amount)

    total += gst_amount
    total_gst += gst_amount - round(amount, 2)

    print(
        item,
        "| Price: ₹", price,
        "| Quantity:", quantity,
        "| GST: 5%",
        "| Final Amount: ₹", gst_amount
    )

print("--------------------------------------")

print("Line Totals:", line_totals)
print("Total GST: ₹", round(total_gst, 2))
print("Final Bill Total: ₹", round(total, 2))

print("======================================")