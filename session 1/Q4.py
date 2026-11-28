#<p>Finish 'gym_members.py' with a while-loop menu (1 Show all, 2 Update fee by name, 3 Remove by name, 4 Exit). Test by updating a member's fee to ₹1,800, removing one member, and removing the unknown name 'Zoya', which must print 'Member not found'. Paste the outputs as a comment at the end of the file. Hint: Loop with `range(len(members))` to find the record whose name matches.</p>

members = [
    ["Yash", 20, "Ahmedabad", 1700, True],
    ["Rahul", 22, "Ahmedabad", 2000, True],
    ["Amit", 25, "Ahmedabad", 1400, True],
    ["Priya", 21, "Ahmedabad", 1800, True],
    ["Neha", 23, "Rajkot", 1600, True]
]

while True:
    print("\n----- GYM MENU -----")
    print("1. Show all")
    print("2. Update fee by name")
    print("3. Remove by name")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        for member in members:
            print(member)

    elif choice == "2":
        name = input("Enter member name: ")
        found = False

        for i in range(len(members)):
            if members[i][0] == name:
                members[i][3] = 1800
                print("Fee updated successfully!")
                found = True
                break

        if found == False:
            print("Member not found")

    elif choice == "3":
        name = input("Enter member name: ")
        found = False

        for i in range(len(members)):
            if members[i][0] == name:
                removed = members.pop(i)
                print("Removed:", removed)
                found = True
                break

        if found == False:
            print("Member not found")

    elif choice == "4":
        print("Exiting program...")
        break

    else:
        print("Invalid choice")

