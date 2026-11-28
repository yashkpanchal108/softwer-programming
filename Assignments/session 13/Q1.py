#<p>Create 'expense_matrix.py' with a nested list `expenses` of 6 rows (January to June) and 4 columns (food, transport, rent share, entertainment), with every amount between ₹500 and ₹15,000. Use a list comprehension to build `month_totals`, one total per row, and print each month with its total. Hint: `[sum(row) for row in expenses]`; `sum()` adds up the numbers in a list.</p>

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

month_totals = [sum(row) for row in expenses]

print("Monthly Expense Report")
print("----------------------")

for month, total in zip(months, month_totals):
    print(month, ":", "₹", total)