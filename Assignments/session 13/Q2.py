#<p>Add a nested list `by_category` to 'expense_matrix.py' with 4 inner lists, each holding one category's 6 monthly amounts, built with a nested list comprehension. Print each category's name with its total. Hint: The outer comprehension runs over the column numbers `range(4)`, and the inner one picks `row[c]` from every row.</p>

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

# Calculate monthly totals
month_totals = [sum(row) for row in expenses]

print("Monthly Expense Report")
print("----------------------")

for month, total in zip(months, month_totals):
    print(month, ":", "₹", total)


# Build category-wise nested list
by_category = [
    [row[c] for row in expenses]
    for c in range(4)
]

# Calculate category totals
print("\nCategory Wise Expense Report")
print("----------------------------")

for category, amounts in zip(categories, by_category):
    print(category, ":", "₹", sum(amounts))