#<p>Finish 'loan_emi_calculator.py' with a while-loop menu (1 Quick EMI, 2 Full summary, 3 Exit) that asks for the principal, annual rate and years and calls the matching function. Test with ₹2,00,000 at 10.5% for 3 years, ₹8,00,000 at 11% for 10 years, and menu choice 9, which must print an error message. Paste the three outputs as a comment at the end of the file. Hint: `input()` returns text; convert it with `float()` or `int()` first.</p>

def quick_emi(principal, annual_rate, years):
    monthly_rate = annual_rate / (12 * 100)
    months = years * 12

    emi = (principal * monthly_rate *
           (1 + monthly_rate) ** months) / (
           (1 + monthly_rate) ** months - 1)

    print("Monthly EMI: ₹", round(emi, 2))


def full_summary(principal, annual_rate, years):
    monthly_rate = annual_rate / (12 * 100)
    months = years * 12

    emi = (principal * monthly_rate *
           (1 + monthly_rate) ** months) / (
           (1 + monthly_rate) ** months - 1)

    total_payment = emi * months
    total_interest = total_payment - principal

    print("Monthly EMI: ₹", round(emi, 2))
    print("Total Payment: ₹", round(total_payment, 2))
    print("Total Interest: ₹", round(total_interest, 2))


while True:
    print("\n----- LOAN EMI CALCULATOR -----")
    print("1. Quick EMI")
    print("2. Full Summary")
    print("3. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        principal = float(input("Enter Principal: "))
        rate = float(input("Enter Annual Interest Rate: "))
        years = int(input("Enter Years: "))
        quick_emi(principal, rate, years)

    elif choice == 2:
        principal = float(input("Enter Principal: "))
        rate = float(input("Enter Annual Interest Rate: "))
        years = int(input("Enter Years: "))
        full_summary(principal, rate, years)

    elif choice == 3:
        print("Thank you!")
        break

    else:
        print("Invalid choice! Please enter 1, 2 or 3.")

