#<p>Finish 'canteen_lambdas.py' with a function `order_total(prices)` that uses `reduce()` with a lambda to add up the prices of an order, and a second lambda with a conditional expression that takes ₹15 off only when the total is above ₹200. Test with orders totalling ₹180, ₹200 and ₹260, and paste the outputs as a comment at the end of the file. Hint: Import it with `from functools import reduce`. Constraint: Each lambda must hold one expression only.</p>


from functools import reduce

# Function to calculate order total using reduce()
def order_total(prices):
    total = reduce(lambda a, b: a + b, prices)
    return total


# Lambda to apply ₹15 discount if total is above ₹200
discount = lambda total: total - 15 if total > 200 else total


# Test 1: Total ₹180
order1 = [100, 50, 30]
total1 = order_total(order1)
print("Order 1 Total:", total1)
print("Final Amount:", discount(total1))


# Test 2: Total ₹200
order2 = [100, 60, 40]
total2 = order_total(order2)
print("Order 2 Total:", total2)
print("Final Amount:", discount(total2))


# Test 3: Total ₹260
order3 = [120, 80, 60]
total3 = order_total(order3)
print("Order 3 Total:", total3)
print("Final Amount:", discount(total3))


