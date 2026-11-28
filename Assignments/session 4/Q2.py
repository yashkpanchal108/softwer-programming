#<p>Extend 'train_timetable.py' to use slicing. For every route, print the two cities with `route[1:3]` and the last two fields with `route[-2:]`. Then print the first three routes with `routes[:3]` and every second route with a step of 2. Hint: The end index of a slice is excluded, so `route[1:3]` stops before index 3.</p>


# train_timetable.py

routes = (
    ("Sabarmati Express", "Ahmedabad", "Mumbai", "06:30", 520, True),
    ("Gujarat Superfast", "Rajkot", "Surat", "07:45", 450, False),
    ("Royal Express", "Ahmedabad", "Jaipur", "09:15", 680, True),
    ("Saurashtra Express", "Surat", "Vadodara", "11:30", 150, False),
    ("Desert Express", "Jaipur", "Delhi", "14:00", 310, True),
    ("Coastal Express", "Mumbai", "Pune", "18:20", 160, False)
)

# Print cities and last two fields
print("----- ROUTE SLICING -----")

for route in routes:
    print("Cities:", route[1:3])
    print("Last Two Fields:", route[-2:])
    print("----------------------")

# Print first three routes
print("\n----- FIRST THREE ROUTES -----")
print(routes[:3])

# Print every second route
print("\n----- EVERY SECOND ROUTE -----")
print(routes[::2])
