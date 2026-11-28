#<p>Add `random.randint()` and `random.random()` to 'tiffin_delivery_desk.py'. Give every order an ID between 1000 and 9999, printed as 'TF-1234', and run a lucky draw: if `random.random()` is below 0.2, the order gets ₹50 off. Print the random value rounded to 2 decimals and whether the discount applied. Hint: `random.random()` returns a float from 0.0 up to, but not including, 1.0.</p>


import math
import random

# Generate Order ID
order_id = random.randint(1000, 9999)
print("Order ID: TF-" + str(order_id))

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

# Calculate bags and free tiffins
bags = math.ceil(tiffins / 4)
free_tiffins = math.floor(tiffins / 5)

# Lucky draw
lucky_value = random.random()

if lucky_value < 0.2:
    discount = 50
    print("Lucky Draw: Discount Applied!")
else:
    discount = 0
    print("Lucky Draw: No Discount")

# Final order summary
print("\n----- ORDER SUMMARY -----")
print("Order ID: TF-" + str(order_id))
print("Total Tiffins:", tiffins)
print("Bags Needed:", bags)
print("Free Tiffins:", free_tiffins)
print("Delivery Charge: ₹", delivery_charge)
print("Random Value:", round(lucky_value, 2))
print("Discount Applied: ₹", discount)
