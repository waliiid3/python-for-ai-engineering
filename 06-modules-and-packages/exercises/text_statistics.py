from collections import Counter

text = input("Enter a sentence: ")

words = text.lower().split()

word_count = len(words)

character_count = len(text)

unique_words = set(words)

word_frequency = Counter(words)

print("\nTEXT STATISTICS")

print("Total words:", word_count)

print("Total characters:", character_count)

print("Unique words:", len(unique_words))

print("Word frequency:", word_frequency)


# STEP-BY-STEP EXPLANATION
#
# 1. We import Counter from Python's collections module.
# 2. The user enters a sentence.
# 3. lower() converts all letters into lowercase.
# 4. split() separates the sentence into individual words.
# 5. len(words) counts the total number of words.
# 6. len(text) counts all characters, including spaces.
# 7. set(words) keeps only unique words.
# 8. len(unique_words) counts the unique words.
# 9. Counter(words) counts how many times each word appears.
# 10. We print the statistics.
#
# NOTE:
# Punctuation is not removed in this beginner version.
# For example, "Python" and "Python!" will count as different words.