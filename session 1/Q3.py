#<p>Add a clean-up step to 'gym_members.py' that removes every inactive member from `members` using `remove()`, then removes the record at index 0 using `pop()` and prints it as 'Removed: ...'. Make at least 2 members inactive before testing. Hint: Removing items while looping over the same list skips elements, so loop over a copy such as `members[:]` or first collect the records to remove.</p>


# gym_members.py

members = [
    ["Yash", 20, "Ahmedabad", 1700, True],
    ["Rahul", 22, "Ahmedabad", 2000, False],
    ["Amit", 25, "Ahmedabad", 1400, False],
    ["Priya", 21, "Ahmedabad", 1800, True],
    ["Neha", 23, "Rajkot", 1600, True],
    ["Karan", 24, "Ahmedabad", 1900, True]
]

# Remove all inactive members
for member in members[:]:
    if member[4] == False:
        members.remove(member)

# Remove record at index 0
removed = members.pop(0)

print("Removed:", removed)

# Print remaining members
print("Final Members List:")
for member in members:
    print(member)
