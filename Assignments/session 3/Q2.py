#<p>Extend 'kirana_bill.py' to add 5% GST on every line. Build a new list `line_totals` with a loop, where each GST-inclusive line amount is rounded to 2 decimals, and print the bill total and the total GST. Hint: Round each line before adding it to the total, so that the printed lines add up to the printed total.</p>


# kirana_bill.py

items = [
    ("Rice", 2, 60),
    ("Wheat", 3, 40),
    ("Sugar", 2, 45),
    ("Oil", 1, 150),
    ("Milk", 2, 30)
]

line_totals = []
total_gst = 0

print("========== KIRANA BILL ==========")
print("Item\tQty\tPrice\tGST\tTotal")

for name, qty, price in items:
    amount = qty * price
    gst = amount * 0.05

    final_amount = round(amount + gst, 2)
    line_gst = round(gst, 2)

    line_totals.append(final_amount)
    total_gst += line_gst

    print(name, qty, price, line_gst, final_amount)

bill_total = round(sum(line_totals), 2)
total_gst = round(total_gst, 2)

print("---------------------------------")
print("Total GST: ₹", total_gst)
print("Bill Total: ₹", bill_total)
