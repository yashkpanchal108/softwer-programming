#<p>Add a list `cumulative` to 'cricket_innings.py' that holds the running total after each over, built with a loop over `range(len(overs))` and `append()`. Print each over's running total next to its runs. Hint: For index `i` above 0, the running total is `cumulative[i - 1] + overs[i]`; the first over is just `overs[0]`.</p>


# cricket_innings.py

overs = [8, 12, 6, 15, 10, 4, 18, 9, 11, 7,
         20, 5, 14, 8, 16, 3, 12, 19, 6, 10]

cumulative = []

# Calculate running total
for i in range(len(overs)):
    if i == 0:
        cumulative.append(overs[0])
    else:
        cumulative.append(cumulative[i - 1] + overs[i])

# Print runs and running total
print("Team: Sabarmati Strikers")
print("Over\tRuns\tRunning Total")

for i in range(len(overs)):
    print(i + 1, "\t", overs[i], "\t", cumulative[i])
