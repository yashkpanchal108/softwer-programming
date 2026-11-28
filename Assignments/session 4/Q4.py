#<p>Finish 'train_timetable.py' with a function `fare(route)` that returns the fare rounded to 2 decimals: distance x ₹1.20 for non-AC and distance x ₹2.10 for AC. Print a fare table with train name, from city, to city and fare for all 6 routes. Test `reschedule` with index 2 and index 8 and paste all outputs as a comment at the end of the file.</p>

routes = [
    ["Rajdhani Express", "Ahmedabad", "Delhi", 950, "AC"],
    ["Shatabdi Express", "Ahmedabad", "Mumbai", 490, "AC"],
    ["Gujarat Express", "Ahmedabad", "Surat", 265, "Non-AC"],
    ["Intercity Express", "Ahmedabad", "Vadodara", 110, "Non-AC"],
    ["Duronto Express", "Mumbai", "Delhi", 1380, "AC"],
    ["Passenger Train", "Rajkot", "Ahmedabad", 215, "Non-AC"]
]


def fare(route):
    distance = route[3]
    train_type = route[4]

    if train_type == "AC":
        return round(distance * 2.10, 2)
    else:
        return round(distance * 1.20, 2)


def reschedule(index):
    if 0 <= index < len(routes):
        print("Train rescheduled successfully:", routes[index][0])
    else:
        print("Invalid route index:", index)


# Fare Table
print("\n========== TRAIN FARE TABLE ==========")
print(f"{'Train Name':22} {'From':15} {'To':15} {'Fare'}")
print("-" * 65)

for route in routes:
    print(f"{route[0]:22} {route[1]:15} {route[2]:15} ₹{fare(route):.2f}")

# Reschedule Testing
print("\n========== RESCHEDULE TESTING ==========")
reschedule(2)
reschedule(8)


