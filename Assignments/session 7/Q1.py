
# College Fest Feedback

feedback = """
the college fest was amazing and full of exciting activities.
the music performance was wonderful and everyone enjoyed dancing.
the food stalls offered tasty dishes and refreshing drinks.
the decoration was beautiful and the campus looked colorful.
the volunteers were helpful and the event was well organized.
"""

# Create empty dictionary

char_freq = {}

# Count each letter using for loop

for ch in feedback:
    if ch.isalpha():
        if ch in char_freq:
            char_freq[ch] += 1
        else:
            char_freq[ch] = 1

# Print letters in alphabetical order

print("===== CHARACTER FREQUENCY =====")

for ch in sorted(char_freq):
    print(ch, ":", char_freq[ch])
