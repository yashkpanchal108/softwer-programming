#<p>Create a file named 'gym_members.py' with a list called `members` holding 6 member records for a fictional gym in Ahmedabad. Each record is itself a list of mixed types: name (string), age (integer), city (string), monthly fee in ₹ (number) and active status (True or False). Print one line per member showing every field, reading each field by its index.</p>


# Create a list of 6 gym members

members = [
    ["Yash", 20, "Ahmedabad", 1500, True],
    ["Rahul", 22, "Ahmedabad", 1800, True],
    ["Amit", 25, "Ahmedabad", 1200, False],
    ["Priya", 21, "Ahmedabad", 1600, True],
    ["Neha", 23, "Ahmedabad", 1400, True],
    ["Karan", 24, "Ahmedabad", 1700, False]
]

# Print all member records using index

for i in range(len(members)):
    print("Name:", members[i][0])
    print("Age:", members[i][1])
    print("City:", members[i][2])
    print("Monthly Fee:", members[i][3])
    print("Active Status:", members[i][4])
    print("----------------------")
