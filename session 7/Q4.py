
# College Fest Feedback Analysis

def analyse(text):

    # Check empty text
    clean_text = text.replace(".", "").replace(",", "").replace("!", "").replace("?", "")

    words = clean_text.split()

    if len(words) == 0:
        print("No words found")
        return

    # Total and unique words
    total_words = len(words)
    unique_words = len(set(words))

    # Create word frequency dictionary
    word_freq = {}

    for word in words:
        word = word.lower()

        if word in word_freq:
            word_freq[word] += 1
        else:
            word_freq[word] = 1

    # Find top word
    stop_words = ['the', 'and', 'was', 'a', 'is', 'to']

    top_word = ""
    highest_count = 0

    for word, count in word_freq.items():
        if word not in stop_words:
            if count > highest_count:
                highest_count = count
                top_word = word

    # Print results
    print("Total words:", total_words)
    print("Unique words:", unique_words)

    if top_word:
        print("Top word:", top_word, "-", highest_count, "times")
    else:
        print("No top word found")


# Take input from user

text = input("Enter your feedback: ")

analyse(text)

