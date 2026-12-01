user_text = input("Enter a word or sentence: ")

# Normalize the input
cleaned_text = user_text.replace(" ", "").lower()

# Reverse the text
reversed_text = cleaned_text[::-1]

# Check palindrome
if cleaned_text == reversed_text:
    print("The input is a palindrome.")
else:
    print("The input is not a palindrome.")


print("\nOriginal Text:", user_text)
print("Normalized Text:", cleaned_text)
print("Reversed Text:", reversed_text)


"""
This program checks whether a word or sentence
is a palindrome or not.

A palindrome is a word or sentence that reads
the same forward and backward.

Example:
    Madam
    Level
    Racecar

1. user_text = input("Enter a word or sentence: ")

   - The input() function asks the user to enter
     a word or sentence.
   - The entered text is stored in user_text.

2. cleaned_text = user_text.replace(" ", "").lower()

   - replace(" ", "") removes all spaces from the text.
   - lower() converts all uppercase letters into
     lowercase letters.
   - This process is called normalization.
   - The cleaned text is stored in cleaned_text.

   Example:
       Original: "Madam"
       Cleaned:  "madam"

       Original: "Hello World"
       Cleaned:  "helloworld"

3. reversed_text = cleaned_text[::-1]

   - This uses Python string slicing to reverse
     the cleaned text.
   - [::-1] reads the string backward.
   - The reversed text is stored in reversed_text.

   Example:
       cleaned_text:  madam
       reversed_text: madam

4. if cleaned_text == reversed_text:

   - This condition compares the cleaned text
     with its reversed version.
   - The == operator checks whether both strings
     are equal.
   - If they are equal, the input is a palindrome.

5. print("The input is a palindrome.")

   - This statement executes when the if condition
     is True.
   - It tells the user that the input is a palindrome.

6. else:

   - The else block executes when the if condition
     is False.
   - This means the original cleaned text and
     reversed text are not equal.

7. print("The input is not a palindrome.")

   - Displays a message saying that the input
     is not a palindrome.

8. print("\nOriginal Text:", user_text)

   - Displays the original text entered by the user.
   - \n creates a blank line before printing.

9. print("Normalized Text:", cleaned_text)

   - Displays the normalized text after removing
     spaces and converting letters to lowercase.

10. print("Reversed Text:", reversed_text)

    - Displays the reversed version of the
      normalized text.

==========================================
IMPORTANT CONCEPTS:
==========================================

input()       : Takes input from the user.
replace()     : Removes spaces from the text.
lower()       : Converts text into lowercase.
[::-1]        : Reverses a string.
if            : Checks a condition.
else          : Executes when the condition is False.
==            : Compares two values for equality.
print()       : Displays output on the screen.


FINAL NOTE:


This program ignores spaces and uppercase/lowercase
differences when checking for a palindrome.

However, it does not remove punctuation or special
characters.

For example:
    Input: Madam
    Result: Palindrome

    Input: Hello
    Result: Not a palindrome.
==========================================
"""
