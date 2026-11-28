#<p>Create a file named 'train_timetable.py' with a tuple `routes` holding 6 route tuples. Each route is a mixed tuple: train name (a fictional name), from city, to city, departure time as an 'HH:MM' string, distance in km (integer) and AC available (True or False). Use real Indian cities. Print each route as one readable line.</p>


# train_timetable.py

# Create a tuple of 6 train routes

routes = (
    ("Sabarmati Express", "Ahmedabad", "Mumbai", "06:30", 520, True),
    ("Gujarat Superfast", "Rajkot", "Surat", "07:45", 450, False),
    ("Royal Express", "Ahmedabad", "Jaipur", "09:15", 680, True),
    ("Saurashtra Express", "Surat", "Vadodara", "11:30", 150, False),
    ("Desert Express", "Jaipur", "Delhi", "14:00", 310, True),
    ("Coastal Express", "Mumbai", "Pune", "18:20", 160, False)
)

# Print all train routes

print("----- TRAIN TIMETABLE -----")

for route in routes:
    print(
        "Train:", route[0],
        "| From:", route[1],
        "| To:", route[2],
        "| Time:", route[3],
        "| Distance:", route[4], "KM",
        "| AC Available:", route[5]
    )
