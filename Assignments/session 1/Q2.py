#<p>Extend 'gym_members.py' to update values: raise the fee of every member from Ahmedabad by ₹200, mark one member inactive by changing the last field of their record, and change the city of another member to 'Rajkot'. Print the full list afterwards. Hint: In `members[2][3] = 1500`, the first index picks the record and the second picks the field. Constraint: Change values by index; do not rebuild the list.</p>


# gym_members.py

members = [
    ["Yash", 20, "Ahmedabad", 1500, True],
    ["Rahul", 22, "Ahmedabad", 1800, True],
    ["Amit", 25, "Ahmedabad", 1200, True],
    ["Priya", 21, "Ahmedabad", 1600, True],
    ["Neha", 23, "Ahmedabad", 1400, True],
    ["Karan", 24, "Ahmedabad", 1700, True]
]

# Increase fee by 200 for Ahmedabad members
for i in range(len(members)):
    if members[i][2] == "Ahmedabad":
        members[i][3] = members[i][3] + 200

# Mark one member inactive
members[2][4] = False

# Change city to Rajkot
members[4][2] = "Rajkot"

# Print updated list
print("Updated Gym Members:")

for i in range(len(members)):
    print(members[i])
