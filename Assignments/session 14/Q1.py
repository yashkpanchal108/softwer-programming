#<p>Create 'society_register.py' with a function `add_flat(register, wing, flat, owner, due)` that stores {'owner': owner, 'due': due} at `register[wing][flat]`, creating the wing's inner dictionary only if the wing is new. Use a while loop that asks for these details, ends when the wing is entered as 'done', and builds `register` for a fictional society. Test with 6 flats in at least 2 wings. Hint: `if wing not in register: register[wing] = {}`.</p>

def add_flat(register, wing, flat, owner, due):
    if wing not in register:
        register[wing] = {}

    register[wing][flat] = {
        'owner': owner,
        'due': due
    }


register = {}

print("Welcome to Green Valley Society Register")

while True:
    wing = input("\nEnter Wing (A/B or done to finish): ")

    if wing.lower() == "done":
        break

    flat = input("Enter Flat Number: ")
    owner = input("Enter Owner Name: ")
    due = float(input("Enter Maintenance Due Amount: "))

    add_flat(register, wing, flat, owner, due)

print("\nSociety Register")
print("----------------")

for wing, flats in register.items():
    print("\nWing:", wing)

    for flat, details in flats.items():
        print("Flat:", flat)
        print("Owner:", details['owner'])
        print("Due: ₹", details['due'])