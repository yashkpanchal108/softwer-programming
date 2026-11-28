#<p>Finish 'tiffin_delivery_desk.py' with a loop that takes 3 orders and prints a bill for each: order ID, distance, bags, free tiffins, delivery charge, discount and total at ₹70 for each paid tiffin. Test with a customer at (3, 4) for 10 tiffins, at (12, 5) for 23 tiffins and at (0, 0) for 1 tiffin. Paste the outputs as a comment at the end of the file; the random parts will differ on every run.</p>


import math
import random

# Take 3 customer orders
for i in range(1, 4):

    print("\n========== ORDER", i, "==========")

    # Generate Order ID
    order_id = random.randint(1000, 9999)

    # Customer coordinates
    x = int(input("Enter X coordinate (0-20): "))
    y = int(input("Enter Y coordinate (0-20): "))

    # Calculate distance
    distance = math.sqrt(x**2 + y**2)

    # Delivery charge
    if distance <= 5:
        delivery_charge = 0
    else:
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
    else:
        discount = 0

    # Calculate total bill
    paid_tiffins = tiffins - free_tiffins
    total = (paid_tiffins * 70) + delivery_charge - discount

    # Print bill
    print("\n========== ORDER BILL ==========")
    print("Order ID: TF-" + str(order_id))
    print("Distance:", round(distance, 1), "km")
    print("Total Tiffins:", tiffins)
    print("Bags Needed:", bags)
    print("Free Tiffins:", free_tiffins)
    print("Delivery Charge: ₹", delivery_charge)
    print("Random Value:", round(lucky_value, 2))
    print("Discount: ₹", discount)
    print("Total Amount: ₹", total)
    print("================================")

