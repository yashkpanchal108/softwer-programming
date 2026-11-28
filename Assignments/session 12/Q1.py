#<p>Create a package folder named `hardware_shop` with an empty `__init__.py` and a module `stock.py`. In `stock.py` write `add_item(inventory, name, qty, price)`, which stores name: {'qty': qty, 'price': price} in a dictionary, and `low_stock(inventory, limit=5)`, which returns the names of items with quantity at or below the limit. In 'run_shop.py', saved next to the folder, import `stock` from the package, add 6 fictional items and print the low-stock names. Hint: Run 'run_shop.py' from the folder that contains `hardware_shop`.</p>

   #hardware_shop/stock.py
def add_item(inventory, name, qty, price):
    inventory[name] = {
        'qty': qty,
        'price': price
    }


def low_stock(inventory, limit=5):
    return [
        name for name, details in inventory.items()
        if details['qty'] <= limit
    ]
      #run_shop.py
from hardware_shop import stock

inventory = {}

stock.add_item(inventory, "Hammer", 3, 250)
stock.add_item(inventory, "Screwdriver", 8, 120)
stock.add_item(inventory, "Drill", 2, 1500)
stock.add_item(inventory, "Wrench", 4, 300)
stock.add_item(inventory, "Nails", 20, 50)
stock.add_item(inventory, "Pliers", 5, 200)

print("Low Stock Items:")

print(stock.low_stock(inventory))