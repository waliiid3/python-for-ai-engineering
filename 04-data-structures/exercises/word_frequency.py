
sentence = input("Enter a sentence: ")

cleaned_sentence = sentence.lower()

for character in ".,!?;:":
    cleaned_sentence = cleaned_sentence.replace(character, "")

words = cleaned_sentence.split()

word_frequency = {}

for word in words:
    word_frequency[word] = word_frequency.get(word, 0) + 1

print("\n========== WORD FREQUENCY ==========")

for word, frequency in word_frequency.items():
    print(f"{word}: {frequency}")

if word_frequency:
    most_common_word = max(
        word_frequency,
        key=word_frequency.get
    )

    print("\nTotal Words:", len(words))
    print("Unique Words:", len(word_frequency))
    print("Most Common Word:", most_common_word)
    print("Frequency:", word_frequency[most_common_word])
else:
    print("No words were entered.")


"""
==========================================
STEP-BY-STEP EXPLANATION
==========================================

STEP 1:
input() asks the user to enter a sentence.


STEP 2:
lower() converts every character to lowercase.

This ensures Python treats "Python" and "python"
as the same word.


STEP 3:
The for loop iterates through the punctuation characters.

replace() removes each punctuation character
by replacing it with an empty string.


STEP 4:
split() separates the cleaned sentence into words.

The result is a list of individual words.


STEP 5:
word_frequency = {} creates an empty dictionary.

This dictionary will store words as keys
and their occurrence counts as values.


STEP 6:
The for loop processes every word in the words list.


STEP 7:
word_frequency.get(word, 0) checks whether
the current word already exists in the dictionary.

If it exists, Python returns its current count.

If it does not exist, Python returns 0.


STEP 8:
Adding 1 increases the word's occurrence count.

The updated count is stored back in the dictionary.


EXAMPLE:
First occurrence of "python": 0 + 1 = 1
Second occurrence of "python": 1 + 1 = 2
Third occurrence of "python": 2 + 1 = 3


STEP 9:
items() returns the dictionary's key-value pairs.

The for loop retrieves each word and its frequency.


STEP 10:
if word_frequency checks whether the dictionary
contains any words.

An empty dictionary evaluates to False.


STEP 11:
max() finds the dictionary key with the highest value.

key=word_frequency.get tells max() to compare
words based on their occurrence counts.


STEP 12:
len(words) gives the total number of words.

len(word_frequency) gives the number of unique words.


STEP 13:
word_frequency[most_common_word] retrieves
the frequency of the most common word.


IMPORTANT CONCEPT:
A dictionary is particularly useful for frequency counting.

Each unique word becomes a key,
and its count becomes a value.
"""
