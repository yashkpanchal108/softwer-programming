#<p>Finish the program by adding the constant `LOAN_DAYS = 14` to 'library_utils.py' and using it inside `days_late`. In 'library_main.py', switch to `import library_utils as lib` and add a while-loop menu (1 Issue book, 2 Return book and show fine, 3 Exit). Test a return on time, a return 7 days late and a return 30 days late. Paste the outputs as a comment at the end of 'library_main.py'. Hint: `as lib` gives the module a short name, used like `lib.LOAN_DAYS`.</p>


LOAN_DAYS = 14


def days_late(issue_day, return_day):
    days_kept = return_day - issue_day

    if days_kept > LOAN_DAYS:
        return days_kept - LOAN_DAYS
    else:
        return 0


def fine_amount(late_days, per_day=2):
    return late_days * per_day


def issue_book(register, member, title, issue_day):
    register.append({
        "member": member,
        "title": title,
        "issue_day": issue_day
    })


def books_of(register, member):
    return [
        book["title"]
        for book in register
        if book["member"] == member
    ]
