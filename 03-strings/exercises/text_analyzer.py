text = input("Enter a paragraph: ")

# Normalize text
cleaned_text = text.strip()
lowercase_text = cleaned_text.lower()

# Count characters and words
character_count = len(cleaned_text)
words = cleaned_text.split()
word_count = len(words)

# Count vowels and consonants
vowels = "aeiou"

vowel_count = 0
consonant_count = 0

for character in lowercase_text:

    if character in vowels:
        vowel_count += 1

    elif character.isalpha():
        consonant_count += 1


# Count a selected word
target_word = input("Enter a word to search for: ").strip().lower()

word_occurrences = lowercase_text.split().count(target_word)

# Display results
print("\n========== TEXT ANALYSIS ==========")

print("Original Text:", text)
print("Characters:", character_count)
print("Words:", word_count)
print("Vowels:", vowel_count)
print("Consonants:", consonant_count)
print("Occurrences of", target_word + ":", word_occurrences)


"""
This program analyzes a paragraph entered by the user.

It performs the following operations:

1. Counts the total number of characters.
2. Counts the total number of words.
3. Counts the total number of vowels.
4. Counts the total number of consonants.
5. Counts how many times a selected word appears.

------------------------------------------
1. text = input("Enter a paragraph: ")
------------------------------------------

- The input() function asks the user to enter
  a paragraph.
- The entered paragraph is stored in the
  variable text.

Example:
    Python is easy and powerful.

------------------------------------------
2. cleaned_text = text.strip()
------------------------------------------

- The strip() method removes unnecessary
  whitespace from the beginning and end
  of the paragraph.
- It does not remove spaces between words.
- The cleaned paragraph is stored in cleaned_text.

Example:
    Original: "   Python is easy   "
    Cleaned:  "Python is easy"

------------------------------------------
3. lowercase_text = cleaned_text.lower()
------------------------------------------

- The lower() method converts all uppercase
  letters into lowercase letters.
- This makes it easier to count vowels,
  consonants, and words without worrying
  about uppercase or lowercase differences.

Example:
    Original: PYTHON
    Lowercase: python

------------------------------------------
4. character_count = len(cleaned_text)
------------------------------------------

- The len() function counts the total number
  of characters in the cleaned paragraph.
- It includes letters, numbers, punctuation,
  and spaces between words.
- Outer whitespace is excluded.

------------------------------------------
5. words = cleaned_text.split()
------------------------------------------

- The split() method divides the paragraph
  into individual words.
- It separates words using whitespace.
- The words are stored in a Python list.

Example:
    Sentence: "Python is easy"

    Result:
    ["Python", "is", "easy"]

------------------------------------------
6. word_count = len(words)
------------------------------------------

- The len() function counts the total number
  of items in the words list.
- Each item represents one word.
- The result is stored in word_count.

Example:
    ["Python", "is", "easy"]

    Word Count = 3

------------------------------------------
7. vowels = "aeiou"
------------------------------------------

- Creates a string containing the five
  English vowels.
- These are a, e, i, o, and u.
- The program uses this string to identify
  vowels in the paragraph.

------------------------------------------
8. vowel_count = 0
   consonant_count = 0
------------------------------------------

- These variables store the total number
  of vowels and consonants.
- Both variables start at zero.
- Their values increase whenever a vowel
  or consonant is found.

------------------------------------------
9. for character in lowercase_text:
------------------------------------------

- A for loop goes through the paragraph
  one character at a time.
- Each character is temporarily stored
  in the variable character.
- The loop continues until all characters
  have been checked.

Example:
    Text: cat

    First iteration: c
    Second iteration: a
    Third iteration: t

------------------------------------------
10. if character in vowels:
        vowel_count += 1
------------------------------------------

- Checks whether the current character
  exists inside the vowels string.
- If the character is a vowel, vowel_count
  increases by one.
- The += 1 operator adds one to the
  existing value.

Example:
    character = "a"

    vowel_count = vowel_count + 1

------------------------------------------
11. elif character.isalpha():
        consonant_count += 1
------------------------------------------

- elif means "else if".
- The isalpha() method checks whether
  the current character is an alphabet letter.
- If the character is an alphabet letter
  but not a vowel, it is counted as a consonant.
- consonant_count increases by one.

IMPORTANT:
    Spaces, numbers, and punctuation marks
    are not counted as vowels or consonants.

------------------------------------------
12. target_word = input(
        "Enter a word to search for: "
    ).strip().lower()
------------------------------------------

- Asks the user to enter a word to search for.
- strip() removes whitespace from both ends.
- lower() converts the search word into lowercase.
- The result is stored in target_word.

Example:
    User enters: PYTHON
    Stored value: python

------------------------------------------
13. word_occurrences =
    lowercase_text.split().count(target_word)
------------------------------------------

This statement performs three operations:

A. lowercase_text.split()

   - Divides the paragraph into individual words.
   - Creates a list of words.

B. .count(target_word)

   - Counts how many times the selected word
     appears in the list.
   - The search is case-insensitive because
     lowercase_text and target_word are lowercase.

C. Stores the result in word_occurrences.

Example:
    Paragraph:
    "Python is easy and Python is useful"

    Search word:
    "python"

    Result:
    2

IMPORTANT:
    This counts exact word matches.
    For example, searching for "python"
    will not count "python3" or "pythonic".

------------------------------------------
14. DISPLAY RESULTS
------------------------------------------

print("\n========== TEXT ANALYSIS ==========")

- Displays the heading for the analysis section.
- \n creates a blank line before the heading.

print("Original Text:", text)

- Displays the original paragraph entered
  by the user.

print("Characters:", character_count)

- Displays the total number of characters.

print("Words:", word_count)

- Displays the total number of words.

print("Vowels:", vowel_count)

- Displays the total number of vowels.

print("Consonants:", consonant_count)

- Displays the total number of consonants.

print("Occurrences of", target_word + ":",
      word_occurrences)

- Displays the selected search word and
  the number of times it appears.

==========================================
IMPORTANT PYTHON CONCEPTS:
==========================================

input()       : Takes input from the user.
strip()       : Removes whitespace from both ends.
lower()       : Converts text into lowercase.
len()         : Counts characters or list items.
split()       : Divides a paragraph into words.
count()       : Counts occurrences of an item.
for           : Repeats code for each character.
if            : Checks a condition.
elif          : Checks another condition.
in            : Checks whether a value exists.
isalpha()     : Checks whether a character is a letter.
+= 1          : Increases a variable by one.
print()       : Displays output on the screen.

==========================================
FINAL NOTE:
==========================================

This program performs basic paragraph analysis.

It counts:
- Total characters.
- Total words.
- Total vowels (a, e, i, o, u).
- Total consonants.
- Occurrences of a selected word.

IMPORTANT:
- Spaces and punctuation are included in
  the character count.
- Spaces and punctuation are not counted
  as vowels or consonants.
- The letter Y is treated as a consonant.
- Word searching is case-insensitive.
- Word searching counts exact matches only.

==========================================
"""