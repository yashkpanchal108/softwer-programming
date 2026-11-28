#<p>Finish 'cricket_innings.py' by printing the over number in which the running total first reached 50, 100 and 150, or 'not reached' when it never did. Run the program for your 20-over list and for a second list of only 8 overs, so that it works with any list length. Paste both outputs as a comment at the end of the file. Hint: Use `len(overs)` instead of the number 20.</p>


def cricket_score(overs):

    cumulative = []
    total = 0

    for i in range(len(overs)):
        total = total + overs[i]
        cumulative.append(total)

    print("\nOver\tRuns\tRunning Total")

    for i in range(len(overs)):
        print(i + 1, "\t", overs[i], "\t", cumulative[i])

    targets = [50, 100, 150]

    for target in targets:
        found = False

        for i in range(len(overs)):
            if cumulative[i] >= target:
                print("Target", target, "reached in Over", i + 1)
                found = True
                break

        if found == False:
            print("Target", target, ": not reached")


# First list - 20 overs
overs = [8, 12, 6, 15, 10, 4, 18, 9, 11, 7,
         20, 5, 14, 8, 16, 3, 12, 19, 6, 10]

print("SABARMATI STRIKERS - 20 OVERS")
cricket_score(overs)


# Second list - 8 overs
overs2 = [5, 8, 10, 6, 4, 7, 3, 5]

print("\nSABARMATI STRIKERS - 8 OVERS")
cricket_score(overs2)

