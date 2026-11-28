
# College Fest Feedback

feedback = """
the college fest was amazing and full of exciting activities.
the music performance was wonderful and everyone enjoyed dancing.
the food stalls offered tasty dishes and refreshing drinks.
the decoration was beautiful and the campus looked colorful.
the volunteers were helpful and the event was well organized.
the college fest was amazing and the music was excellent.
"""

# Remove punctuation

clean_feedback = feedback.replace(".", "").replace(",", "").replace("!", "").replace("?", "")

# Split into words

words = clean_feedback.split()

# Create word frequency dictionary

word_freq = {}

for word in words:
    if word in word_freq:
        word_freq[word] += 1
    else:
        word_freq[word] = 1


# Print repeated words

print("===== REPEATED WORDS =====")

for word, count in word_freq.items():
    if count >= 2:
        print(word, ":", count)


# Find most frequent word (ignoring stop words)

stop_words = ['the', 'and', 'was', 'a', 'is', 'to']

top_word = ""
highest_count = 0

for word, count in word_freq.items():
    if word not in stop_words:
        if count > highest_count:
            highest_count = count
            top_word = word

print("\nTop word:", top_word, "-", highest_count)
