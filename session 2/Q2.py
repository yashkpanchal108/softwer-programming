#<p>Extend 'cricket_innings.py' to loop with `range(len(overs))` and print 'Over N: runs' for every over, with N starting at 1. Then print the over number with the highest runs and the over number with the lowest runs; for a tie, report the first one. Constraint: Do not use `max()`, `min()`, `sum()` or `enumerate()`; use a loop and indexing.</p>


# cricket_innings.py

overs = [8, 12, 6, 15, 10, 4, 18, 9, 11, 7,
         20, 5, 14, 8, 16, 3, 12, 19, 6, 10]

# Print every over
for i in range(len(overs)):
    print("Over", i + 1, ":", overs[i])

# Find highest and lowest runs
highest = overs[0]
lowest = overs[0]

highest_over = 1
lowest_over = 1

for i in range(len(overs)):
    if overs[i] > highest:
        highest = overs[i]
        highest_over = i + 1

    if overs[i] < lowest:
        lowest = overs[i]
        lowest_over = i + 1

print("\nHighest Runs:", highest)
print("Highest Scoring Over:", highest_over)

print("Lowest Runs:", lowest)
print("Lowest Scoring Over:", lowest_over)
