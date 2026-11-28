#<p>Add `issue_book(register, member, title, issue_day)` and `books_of(register, member)` to 'library_utils.py'. `issue_book` appends a dictionary with those four details to the `register` list, and `books_of` returns the titles issued to that member. In 'library_main.py', bring them in with `from library_utils import issue_book, books_of`, issue 5 books to 3 invented members and print each member's titles.</p>


def days_late(issue_day, return_day):
    days_kept = return_day - issue_day
    return days_kept - 14 if days_kept > 14 else 0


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

from library_utils import issue_book, books_of

# Create empty register
register = []

# Issue 5 books to 3 members
issue_book(register, "Rahul", "Python Basics", 10)
issue_book(register, "Rahul", "Data Structures", 12)

issue_book(register, "Priya", "Computer Networks", 15)
issue_book(register, "Priya", "Database Management", 18)

issue_book(register, "Amit", "Web Development", 20)

# Print books of each member
print("Rahul's Books:", books_of(register, "Rahul"))
print("Priya's Books:", books_of(register, "Priya"))
print("Amit's Books:", books_of(register, "Amit"))
