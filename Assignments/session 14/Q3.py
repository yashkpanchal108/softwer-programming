#<p>Finish 'society_register.py' with a report that loops through `register.items()` and the flats inside each wing. For every wing, print the flats, the total dues, the total paid and the outstanding amount, followed by the outstanding amount for the whole society. Run it on your 6 flats and 5 payments and paste the output as a comment at the end of the file. Hint: A flat with no payments yet has no 'payments' key, so check `'payments' in details` first.</p>

def add_flat(register, wing, flat, owner, due):
    if wing not in register:
        register[wing] = {}

    register[wing][flat] = {
        'owner': owner,
        'due': due
    }


def record_payment(register, wing, flat, month, amount):
    if wing in register and flat in register[wing]:

        if 'payments' not in register[wing][flat]:
            register[wing][flat]['payments'] = {}

        register[wing][flat]['payments'][month] = amount

    else:
        print("Flat not found")


register = {}

# Add 6 flats
add_flat(register, "A", "101", "Rahul", 1500)
add_flat(register, "A", "102", "Amit", 2000)
add_flat(register, "A", "103", "Karan", 1000)

add_flat(register, "B", "201", "Priya", 2500)
add_flat(register, "B", "202", "Neha", 1800)
add_flat(register, "B", "203", "Raj", 1200)

# Record 5 payments
record_payment(register, "A", "101", "January", 1500)
record_payment(register, "A", "101", "February", 1500)
record_payment(register, "A", "102", "January", 2000)
record_payment(register, "B", "201", "January", 2500)
record_payment(register, "C", "301", "January", 1000)

# Society Payment Report
print("\n===== Society Payment Report =====")

society_outstanding = 0

for wing, flats in register.items():

    print("\nWing:", wing)

    total_dues = 0
    total_paid = 0

    for flat, details in flats.items():

        due = details['due']
        paid = 0

        if 'payments' in details:
            paid = sum(details['payments'].values())

        outstanding = due - paid

        total_dues += due
        total_paid += paid

        print("\nFlat:", flat)
        print("Owner:", details['owner'])
        print("Total Due: ₹", due)
        print("Total Paid: ₹", paid)
        print("Outstanding: ₹", outstanding)

    wing_outstanding = total_dues - total_paid
    society_outstanding += wing_outstanding

    print("\nWing Total Due: ₹", total_dues)
    print("Wing Total Paid: ₹", total_paid)
    print("Wing Outstanding: ₹", wing_outstanding)

print("\n================================")
print("Total Society Outstanding: ₹", society_outstanding)

