
# PG Room Register with Meals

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

# Calculate monthly bill

print("===== MONTHLY PG BILLS =====")

for room, details in rooms.items():

    if details['occupant'] is not None:

        meals = details['meals']

        daily_meal_cost = (
            (30 if meals['breakfast'] else 0) +
            (60 if meals['lunch'] else 0) +
            (60 if meals['dinner'] else 0)
        )

        monthly_bill = details['rent'] + (daily_meal_cost * 30)

        print(
            room,
            "|",
            details['occupant'],
            "| Monthly Bill: ₹",
            monthly_bill
        )
