#<p>Create 'tiffin_delivery_desk.py' that uses `import math` and `math.sqrt()` to find the straight-line distance in km between a kitchen at (0, 0) and a customer at (x, y), where the user types x and y as whole numbers from 0 to 20. Print the distance rounded to 1 decimal, and 'Free delivery' when it is 5 km or less. Test with (3, 4), which must give 5.0, and with (12, 5).</p>


import math

# Take customer coordinates
x = int(input("Enter customer X coordinate (0-20): "))
y = int(input("Enter customer Y coordinate (0-20): "))

# Calculate straight-line distance
distance = math.sqrt(x**2 + y**2)

# Print distance rounded to 1 decimal
print("Delivery Distance:", round(distance, 1), "km")

# Check free delivery
if distance <= 5:
    print("Free delivery")
else:
    print("Delivery charges applicable")
