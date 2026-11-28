#<p>Build `big_expenses` in 'expense_matrix.py', a flat list of (month name, category name, amount) tuples for every amount above ₹5,000, using one list comprehension with two `for` clauses and an `if`. Print it one tuple per line. Hint: In a comprehension with two `for` clauses, the outer loop is written first.</p>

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

# Find expenses above 5000
big_expenses = [
    (months[i], categories[j], expenses[i][j])
    for i in range(6)
    for j in range(4)
    if expenses[i][j] > 5000
]

print("\nBig Expenses (Above ₹5000):")

for item in big_expenses:
    print(item)