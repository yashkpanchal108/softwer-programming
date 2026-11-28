#<p>Add a function `loan_summary(principal, annual_rate=10.5, years=3, fee_percent=1)` to 'loan_emi_calculator.py' that returns a tuple of EMI, total payable, total interest and processing fee in ₹, each rounded to 2 decimals. Call it as `loan_summary(300000, fee_percent=0.5)` and print each value with a label. Constraint: Inside `loan_summary`, call `monthly_emi` using keyword arguments.</p>


# Loan EMI Calculator

def monthly_emi(principal, annual_rate=10.5, years=3):
    r = annual_rate / 12 / 100
    n = years * 12

    emi = (principal * r * (1 + r) ** n) / ((1 + r) ** n - 1)

    return emi


# Loan Summary Function

def loan_summary(principal, annual_rate=10.5, years=3, fee_percent=1):

    emi = monthly_emi(
        principal=principal,
        annual_rate=annual_rate,
        years=years
    )

    total_payable = emi * years * 12

    total_interest = total_payable - principal

    processing_fee = principal * fee_percent / 100

    return (
        round(emi, 2),
        round(total_payable, 2),
        round(total_interest, 2),
        round(processing_fee, 2)
    )


# Call loan_summary function

emi, total, interest, fee = loan_summary(300000, fee_percent=0.5)

# Print Loan Summary

print("===== LOAN SUMMARY =====")
print("Monthly EMI: ₹", emi)
print("Total Payable: ₹", total)
print("Total Interest: ₹", interest)
print("Processing Fee: ₹", fee)
