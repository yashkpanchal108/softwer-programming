#<p>Build a nested dictionary named `rooms` in a file named 'pg_room_register.py' for 6 rooms of a fictional PG in Surat. Each key is a room number such as 'R101', and each value is a dictionary with 'occupant' (a name or None), 'rent' (₹4,000 to ₹9,000) and 'sharing' (1, 2 or 3). Loop with `items()` and print one line per room showing the room, the occupant or 'Vacant', and the rent.</p>

# Create nested dictionary for 6 PG rooms

rooms = {
    'R101': {'occupant': 'Rahul', 'rent': 5000, 'sharing': 1},
    'R102': {'occupant': 'Amit', 'rent': 6000, 'sharing': 2},
    'R103': {'occupant': 'Priya', 'rent': 7000, 'sharing': 1},
    'R104': {'occupant': None, 'rent': 4500, 'sharing': 3},
    'R105': {'occupant': 'Karan', 'rent': 8000, 'sharing': 2},
    'R106': {'occupant': 'Meera', 'rent': 9000, 'sharing': 1}
}

# Print room details

print("PG Room Register - Surat")
print("------------------------")

for room, details in rooms.items():
    occupant = details['occupant']

    if occupant is None:
        occupant = "Vacant"

    print(room, "|", occupant, "| Rent: ₹", details['rent'])
