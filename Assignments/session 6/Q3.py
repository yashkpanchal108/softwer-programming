
# Tuition Fee Book

students = [
    "Rahul", "Amit", "Priya", "Meera",
    "Karan", "Jay", "Riya", "Arjun"
]

fees = [1000, 1200, 1500, 1800, 2000, 2200, 900, 2500]

status = [
    "Paid", "Pending", "Paid", "Pending",
    "Paid", "Pending", "Paid", "Pending"
]

# Create fee dictionary

fee_book = dict(zip(students, fees))

# Create payment status dictionary

paid_status = {}

for i in range(len(students)):
    paid_status[students[i]] = status[i]


# Combine both dictionaries into ledger

ledger = {}

for name, fee in fee_book.items():
    ledger[name] = {
        'fee': fee,
        'status': paid_status[name]
    }


# Print Ledger

print("===== STUDENT LEDGER =====")

for name, details in ledger.items():
    print(name, details)


# Calculate total pending amount and paid students

total_pending = 0
paid_count = 0

for name, details in ledger.items():

    if details['status'] == "Pending":
        total_pending += details['fee']

    elif details['status'] == "Paid":
        paid_count += 1


print("\nTotal Pending Amount: ₹", total_pending)
print("Number of Students Paid:", paid_count)
