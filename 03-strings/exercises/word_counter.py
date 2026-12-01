sentence = input("Enter a sentence: ")

# Remove unnecessary whitespace
cleaned_sentence = sentence.strip()

# Split sentence into words
words = cleaned_sentence.split()

# Calculate counts
word_count = len(words)
character_count = len(cleaned_sentence)
character_count_with_spaces = len(sentence)

print("\n========== TEXT ANALYSIS ==========")

print("Original Sentence:", sentence)
print("Words:", word_count)
print("Characters (without outer whitespace):", character_count)
print("Characters (including all whitespace):", character_count_with_spaces)


"""
This program analyzes a sentence entered by the user.
It calculates the total number of words and characters
in the sentence.

It also calculates characters with and without
outer whitespace (spaces at the beginning and end).

1. sentence = input("Enter a sentence: ")

   - The input() function asks the user to enter
     a sentence.
   - The entered sentence is stored in the variable
     sentence.

2. cleaned_sentence = sentence.strip()

   - The strip() method removes unnecessary whitespace
     from the beginning and end of the sentence.
   - It does not remove spaces between words.
   - The cleaned sentence is stored in cleaned_sentence.

   Example:
       Original: "   Python is easy   "
       Cleaned:  "Python is easy"

3. words = cleaned_sentence.split()

   - The split() method divides the sentence into
     individual words.
   - It separates words using whitespace.
   - The resulting words are stored in a list called words.

   Example:
       Sentence: "Python is easy"
       Words: ["Python", "is", "easy"]

4. word_count = len(words)

   - The len() function counts the total number of
     items in the words list.
   - Each item represents one word.
   - The total is stored in word_count.

   Example:
       ["Python", "is", "easy"]
       Word Count = 3

5. character_count = len(cleaned_sentence)

   - The len() function counts all characters in
     the cleaned sentence.
   - It includes letters, numbers, punctuation,
     and spaces between words.
   - Outer whitespace is excluded because strip()
     removed it earlier.
   - The result is stored in character_count.

6. character_count_with_spaces = len(sentence)

   - This counts every character in the original
     sentence entered by the user.
   - It includes letters, punctuation, spaces between
     words, and whitespace at the beginning and end.
   - The result is stored in character_count_with_spaces.

7. print("\n========== TEXT ANALYSIS ==========")

   - Displays a heading for the text analysis section.
   - \n creates a blank line before the heading.

8. print("Original Sentence:", sentence)

   - Displays the original sentence entered by the user.

9. print("Words:", word_count)

   - Displays the total number of words.

10. print("Characters (without outer whitespace):",
          character_count)

    - Displays the total number of characters after
      removing whitespace from the beginning and end.

11. print("Characters (including all whitespace):",
          character_count_with_spaces)

    - Displays the total number of characters in
      the original sentence, including all whitespace.

==========================================
IMPORTANT PYTHON CONCEPTS:
==========================================

input()       : Takes input from the user.
strip()       : Removes whitespace from both ends.
split()       : Divides a sentence into a list of words.
len()         : Counts the number of items or characters.
print()       : Displays information on the screen.
\n            : Creates a new line.

==========================================
FINAL NOTE:
==========================================

This program performs basic text analysis.

- Word Count:
  Counts the total number of words.

- Character Count:
  Counts characters after removing outer whitespace.

- Character Count with Spaces:
  Counts all characters in the original sentence,
  including all whitespace.

IMPORTANT:
The len() function counts spaces and punctuation
as characters too.

==========================================
"""
