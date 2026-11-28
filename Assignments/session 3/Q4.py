#<p>Finish 'kirana_bill.py' by building a list `premium_items` with the names of items priced above ₹100, arranging it A to Z with `.sort()`, and printing it under 'Premium items'. Make sure at least 3 of your items cost more than ₹100. Run the whole program and paste the output as a comment at the end of the file. Hint: `.sort()` returns None, so write `premium_items.sort()` on its own line.</p>


# kirana_bill.py

# Practical 1: Grocery Items

items = ["Rice", "Wheat", "Sugar", "Oil",
         "Milk", "Tea", "Soap", "Biscuits"]

prices = [60.50, 45.75, 50.00, 120.50,
          30.00, 150.00, 40.00, 125.50]

qty = [2, 3, 2, 1, 5, 1, 3, 4]

print("----- GROCERY BILL -----")

for item, price, quantity in zip(items, prices, qty):
    amount = round(price * quantity, 2)
    print(item, ":", amount)


# Practical 2: Add GST

line_totals = []
total_bill = 0
total_gst = 0

print("\n----- BILL WITH GST -----")

for item, price, quantity in zip(items, prices, qty):

    amount = round(price * quantity, 2)
    gst = round(amount * 5 / 100, 2)

    final_amount = round(amount + gst, 2)

    line_totals.append(final_amount)

    total_bill = round(total_bill + final_amount, 2)
    total_gst = round(total_gst + gst, 2)

    print(item, ":", final_amount)

print("Total GST:", total_gst)
print("Total Bill:", total_bill)


# Practical 3: Top 3 Costliest Items

combined = list(zip(line_totals, items))

sorted_items = sorted(combined, reverse=True)

print("\n----- TOP 3 COSTLIEST ITEMS -----")

for amount, name in sorted_items[:3]:
    print(name, ":", amount)


# Practical 4: Premium Items

premium_items = []

for item, price in zip(items, prices):
    if price > 100:
        premium_items.append(item)

premium_items.sort()

print("\n----- PREMIUM ITEMS -----")

for item in premium_items:
    print(item)

