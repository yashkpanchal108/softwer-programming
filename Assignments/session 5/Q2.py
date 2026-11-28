#<p>Extend 'pg_room_register.py' to update values in place: raise the rent of every room with sharing 1 by 10% (rounded to a whole rupee with `round()`), change the occupant of 'R103' to a new name, and set one occupied room's occupant back to None. Print the register before and after the changes. Hint: A nested value needs two keys, like `rooms['R103']['occupant'] = 'Meera'`.</p>


rooms = {
    'R101': {'occupant': 'Rahul', 'rent': 5000, 'sharing': 1},
    'R102': {'occupant': 'Amit', 'rent': 6000, 'sharing': 2},
    'R103': {'occupant': 'Priya', 'rent': 7000, 'sharing': 1},
    'R104': {'occupant': None, 'rent': 4500, 'sharing': 3},
    'R105': {'occupant': 'Karan', 'rent': 8000, 'sharing': 2},
    'R106': {'occupant': 'Meera', 'rent': 9000, 'sharing': 1}
}

# Function to print register

def print_register():
    for room, details in rooms.items():
        occupant = details['occupant'] or 'Vacant'
        print(room, "|", occupant, "| Rent: ₹", details['rent'])


# Print before changes

print("BEFORE CHANGES")
print_register()


# Increase rent by 10% for sharing 1

for room, details in rooms.items():
    if details['sharing'] == 1:
        details['rent'] = round(details['rent'] * 1.10)


# Change R103 occupant

rooms['R103']['occupant'] = 'Meera Patel'


# Make R105 vacant

rooms['R105']['occupant'] = None


# Print after changes

print("\nAFTER CHANGES")
print_register()
