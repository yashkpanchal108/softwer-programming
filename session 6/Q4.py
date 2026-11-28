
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


# Function to convert lists into dictionary

def lists_to_dict(keys, values):

    if len(keys) != len(values):
        print("Lists differ in length")
        return {}

    result = {}

    for i in range(len(keys)):
        result[keys[i]] = values[i]

    return result


# Create fee dictionary

fee_book = lists_to_dict(students, fees)

# Create status dictionary

paid_status = lists_to_dict(students, status)


# Create nested ledger dictionary

ledger = {}

for name, fee in fee_book.items():
    ledger[name] = {
        'fee': fee,
        'status': paid_status[name]
    }

print("===== STUDENT LEDGER =====")

for name, details in ledger.items():
    print(name, details)


# Test 1: 8 names and 8 fees

print("\n===== TEST 1 =====")

test1 = lists_to_dict(students, fees)
print(test1)


# Test 2: 8 names and 7 fees

print("\n===== TEST 2 =====")

test2 = lists_to_dict(students, fees[:7])
print(test2)


