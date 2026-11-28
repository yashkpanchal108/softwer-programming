#<p>Add a module `pricing.py` to the `hardware_shop` package with `gst_amount(price, rate=18)` and `cart_total(inventory, cart)`, where `cart` is a dictionary of item name to quantity bought. `cart_total` returns the total including GST, rounded to 2 decimals, and prints a message and skips any cart item missing from the inventory. Import `pricing` in 'run_shop.py' and print the total for a cart of 3 items. Constraint: Use an `if ... in` check; do not use try/except.</p>

from hardware_shop import stock, pricing

inventory = {}

stock.add_item(inventory, "Hammer", 10, 250)
stock.add_item(inventory, "Screwdriver", 8, 120)
stock.add_item(inventory, "Drill", 5, 1500)
stock.add_item(inventory, "Wrench", 4, 300)
stock.add_item(inventory, "Nails", 20, 50)
stock.add_item(inventory, "Pliers", 5, 200)

cart = {
    "Hammer": 2,
    "Screwdriver": 3,
    "Drill": 1
}

total = pricing.cart_total(inventory, cart)

print("Cart Total Including GST: ₹", total)