#<p>Change `monthly_emi` in 'loan_emi_calculator.py' so that `annual_rate` defaults to 10.5 and `years` defaults to 3. Then print the EMI for three calls: only ₹2,00,000 as the principal; ₹2,00,000 with `years=7`; and all three values as keywords in the order `years=2, principal=250000, annual_rate=8`. Hint: Parameters with default values must come after those without, and a positional argument cannot follow a keyword argument in a call.</p>


# Loan EMI Calculator

def monthly_emi(principal, annual_rate=10.5, years=3):

    r = annual_rate / 12 / 100
    n = years * 12

    emi = (principal * r * (1 + r) ** n) / ((1 + r) ** n - 1)

    return emi


# Call 1: Only principal

emi1 = monthly_emi(200000)
print("EMI 1: ₹", round(emi1, 2))


# Call 2: Principal with years=7

emi2 = monthly_emi(200000, years=7)
print("EMI 2: ₹", round(emi2, 2))


# Call 3: All keyword arguments

emi3 = monthly_emi(years=2, principal=250000, annual_rate=8)
print("EMI 3: ₹", round(emi3, 2))
