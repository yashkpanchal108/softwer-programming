#<p>Finish 'pg_room_register.py' by asking the user for a room number and printing that room's occupant and monthly bill, or 'Vacant' for a vacant room. Test with a vacant room, an occupied room with all three meals, and 'R999', which must print 'Room not found'. Paste the three outputs as a comment at the end of the file. Hint: Check `if room in rooms:` before reading the key. Constraint: Do not use try/except.</p>


# PG Room Register

rooms = {
    'R101': {
        'occupant': 'Rahul',
        'rent': 5000,
        'sharing': 1,
        'meals': {'breakfast': True, 'lunch': True, 'dinner': True}
    },
    'R102': {
        'occupant': 'Amit',
        'rent': 6000,
        'sharing': 2,
        'meals': {'breakfast': True, 'lunch': False, 'dinner': True}
    },
    'R103': {
        'occupant': 'Meera Patel',
        'rent': 7700,
        'sharing': 1,
        'meals': {'breakfast': True, 'lunch': True, 'dinner': False}
    },
    'R104': {
        'occupant': None,
        'rent': 4500,
        'sharing': 3,
        'meals': {'breakfast': False, 'lunch': False, 'dinner': False}
    },
    'R105': {
        'occupant': None,
        'rent': 8000,
        'sharing': 2,
        'meals': {'breakfast': True, 'lunch': True, 'dinner': True}
    },
    'R106': {
        'occupant': 'Meera',
        'rent': 9900,
        'sharing': 1,
        'meals': {'breakfast': True, 'lunch': True, 'dinner': True}
    }
}

# Ask user for room number

room = input("Enter room number: ")

if room in rooms:

    details = rooms[room]

    if details['occupant'] is None:
        print("Vacant")

    else:
        meals = details['meals']

        daily_meal_cost = (
            (30 if meals['breakfast'] else 0) +
            (60 if meals['lunch'] else 0) +
            (60 if meals['dinner'] else 0)
        )

        monthly_bill = details['rent'] + (daily_meal_cost * 30)

        print("Occupant:", details['occupant'])
        print("Monthly Bill: ₹", monthly_bill)

else:
    print("Room not found")


# ===== THREE TEST OUTPUTS =====

# Test 1:
# Enter room number: R104
# Vacant

# Test 2:
# Enter room number: R101
# Occupant: Rahul
# Monthly Bill: ₹ 9500

# Test 3:
# Enter room number: R999
# Room not found
