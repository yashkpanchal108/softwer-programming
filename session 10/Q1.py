#<p>Create a module file named 'library_utils.py' with a function `days_late(issue_day, return_day)`, which returns how many days a book is late when it is kept more than 14 days (0 if not late), and `fine_amount(late_days, per_day=2)`, which returns the fine in ₹. In 'library_main.py', saved in the same folder, use `import library_utils` and print the fine for a book issued on day 10 and returned on day 31. Hint: Run 'library_main.py', not the module. Constraint: Do not call `print()` or `input()` at the top level of the module.</p>


def days_late(issue_day, return_day):
    days_kept = return_day - issue_day

    if days_kept > 14:
        return days_kept - 14
    else:
        return 0


def fine_amount(late_days, per_day=2):
    return late_days * per_day
