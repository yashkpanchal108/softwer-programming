expenses = [
    [3000, 1200, 5000, 1500],   # January
    [3500, 1000, 5000, 2000],   # February
    [4000, 1500, 5000, 1800],   # March
    [3200, 1300, 5000, 1200],   # April
    [4500, 1600, 5000, 2500],   # May
    [3800, 1400, 5000, 2000]    # June
]

months = ["January", "February", "March",
          "April", "May", "June"]

categories = ["Food", "Transport", "Rent Share", "Entertainment"]

# Monthly totals
month_totals = [sum(row) for row in expenses]

print("Monthly Expense Report")

for month, total in zip(months, month_totals):
    print(month, ":", "₹", total)

# Category-wise nested list
by_category = [
    [row[c] for row in expenses]
    for c in range(4)
]

print("\nCategory Wise Expense Report")

for category, amounts in zip(categories, by_category):
    print(category, ":", "₹", sum(amounts))

# Expenses above ₹5000
big_expenses = [
    (months[i], categories[j], expenses[i][j])
    for i in range(6)
    for j in range(4)
    if expenses[i][j] > 5000
]

print("\nBig Expenses (Above ₹5000):")

for item in big_expenses:
    print(item)

# Savings Plan using nested list comprehension
savings_plan = [
    [
        round(amount * 0.9) if c in (1, 3) else amount
        for c, amount in enumerate(row)
    ]
    for row in expenses
]

print("\nOld Total vs New Total")
print("----------------------")

for month, old_row, new_row in zip(months, expenses, savings_plan):
    old_total = sum(old_row)
    new_total = sum(new_row)

    print(month, ": Old =", old_total, "| New =", new_total)

