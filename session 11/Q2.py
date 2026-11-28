#<p>Extend 'tiffin_delivery_desk.py' to price an order. Ask for the number of tiffins (1 to 40) and print the bags needed (4 tiffins per bag, rounded up with `math.ceil()`), the free tiffins earned (1 for every 5 full tiffins, with `math.floor()`) and the delivery charge (₹10 per started km, using `math.ceil()` on the distance, ₹0 if free delivery).</p>


import math

# Customer coordinates
x = int(input("Enter customer X coordinate (0-20): "))
y = int(input("Enter customer Y coordinate (0-20): "))

# Calculate distance
distance = math.sqrt(x**2 + y**2)

print("Delivery Distance:", round(distance, 1), "km")

# Free delivery check
if distance <= 5:
    print("Free delivery")
    delivery_charge = 0
else:
    print("Delivery charges applicable")
    delivery_charge = math.ceil(distance) * 10

# Number of tiffins
tiffins = int(input("Enter number of tiffins (1-40): "))

# Calculate bags (4 tiffins per bag)
bags = math.ceil(tiffins / 4)

# Calculate free tiffins (1 for every 5 full tiffins)
free_tiffins = math.floor(tiffins / 5)

# Print order details
print("\n----- ORDER SUMMARY -----")
print("Total Tiffins:", tiffins)
print("Bags Needed:", bags)
print("Free Tiffins:", free_tiffins)
print("Delivery Charge: ₹", delivery_charge)
