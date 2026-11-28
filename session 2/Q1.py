#<p>Create a file named 'cricket_innings.py' with a list `overs` holding the runs scored in each of 20 overs by a fictional team, 'Sabarmati Strikers', with every value between 0 and 22. Use a for loop directly on the list to calculate and print the total score and the number of overs in which 10 or more runs were scored.</p>


# cricket_innings.py

# Runs scored in 20 overs
overs = [8, 12, 6, 15, 10, 4, 18, 9, 11, 7,
         20, 5, 14, 8, 16, 3, 12, 19, 6, 10]

total_score = 0
count = 0

# Calculate total score and count overs
for runs in overs:
    total_score = total_score + runs

    if runs >= 10:
        count = count + 1

print("Team: Sabarmati Strikers")
print("Total Score:", total_score)
print("Overs with 10 or more runs:", count)
