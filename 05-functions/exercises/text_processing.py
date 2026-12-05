def clean_text(text):
    return text.strip().lower()


def count_words(text):
    return len(text.split())


def count_characters(text):
    return len(text)


def count_vowels(text):
    vowels = "aeiou"
    count = 0

    for character in text:
        if character in vowels:
            count += 1

    return count


def reverse_text(text):
    return text[::-1]


def analyze_text(text):
    cleaned = clean_text(text)

    return {
        "cleaned_text": cleaned,
        "word_count": count_words(cleaned),
        "character_count": count_characters(cleaned),
        "vowel_count": count_vowels(cleaned),
        "reversed_text": reverse_text(cleaned)
    }


def main():
    text = input("Enter a sentence: ")

    result = analyze_text(text)

    print("\n========== TEXT ANALYSIS ==========")
    print("Cleaned Text:", result["cleaned_text"])
    print("Words:", result["word_count"])
    print("Characters:", result["character_count"])
    print("Vowels:", result["vowel_count"])
    print("Reversed Text:", result["reversed_text"])


main()


# ==========================================
# STEP-BY-STEP EXPLANATION
# ==========================================

# STEP 1:
# clean_text() removes outer whitespace and converts
# the text to lowercase.

# STEP 2:
# count_words() splits the text into words
# and returns their count.

# STEP 3:
# count_characters() returns the total number of characters.

# STEP 4:
# count_vowels() loops through every character.
# If a character is a vowel, the counter increases.

# STEP 5:
# reverse_text() uses [::-1] to reverse the text.

# STEP 6:
# analyze_text() calls the smaller processing functions.
# It collects their results in a dictionary.

# STEP 7:
# main() receives the user's sentence.

# STEP 8:
# The analysis result is displayed using dictionary keys.

# IMPORTANT:
# Character counts include spaces and punctuation.
# This exercise recognizes English vowels only.
