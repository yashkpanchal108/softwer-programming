#<p>Create 'kirana_bill.py' with three lists of 8 grocery items: `items` (names), `prices` (₹ per unit, such as 49.5 or 112.75) and `qty` (1 to 5). Use `zip()` to loop through all three lists together and print each item with its line amount (price x quantity) rounded to 2 decimals with `round()`. Hint: `zip(items, prices, qty)` gives one tuple per row. Constraint: Do not use `range()` or indexes.</p>


items = ["Rice", "Wheat", "Sugar", "Oil",
         "Milk", "Tea", "Soap", "Biscuits"]

prices = [60.50, 45.75, 50.00, 120.50,
          30.00, 150.00, 40.00, 25.50]

qty = [2, 3, 2, 1, 5, 1, 3, 4]

print("----- GROCERY BILL -----")

for item, price, quantity in zip(items, prices, qty):
    amount = round(price * quantity, 2)
    print(item, ":", amount)
