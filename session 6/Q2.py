
# Tuition Fee Book

students = [
    "Rahul",
    "Amit",
    "Priya",
    "Meera",
    "Karan",
    "Jay",
    "Riya",
    "Arjun"
]

fees = [1000, 1200, 1500, 1800, 2000, 2200, 900, 2500]

# Create fee dictionary using zip()

fee_book = dict(zip(students, fees))

print("===== TUITION FEE BOOK =====")

for name, fee in fee_book.items():
    print(name, ": ₹", fee)


# Add payment status list

status = [
    "Paid",
    "Pending",
    "Paid",
    "Pending",
    "Paid",
    "Pending",
    "Paid",
    "Pending"
]


# Create paid_status dictionary using for loop

paid_status = {}

for i in range(len(students)):
    paid_status[students[i]] = status[i]


# Print Pending Students

print("\n===== PENDING STUDENTS =====")

for name, payment in paid_status.items():
    if payment == "Pending":
        print(name)
