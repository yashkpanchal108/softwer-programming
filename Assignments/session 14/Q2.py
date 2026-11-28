#<p>Add a function `record_payment(register, wing, flat, month, amount)` to 'society_register.py' that creates a 'payments' dictionary inside the flat's dictionary on the first payment, then stores month: amount in it. Print 'Flat not found' for an unknown wing or flat. Record 5 payments, including two months for one flat and one for a flat that does not exist. Constraint: Do not use try/except.</p>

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


# Display society register
print("\nSociety Payment Register")
print("------------------------")

for wing, flats in register.items():
    print("\nWing:", wing)

    for flat, details in flats.items():
        print("\nFlat:", flat)
        print("Owner:", details['owner'])
        print("Due: ₹", details['due'])

        if 'payments' in details:
            print("Payments:", details['payments'])