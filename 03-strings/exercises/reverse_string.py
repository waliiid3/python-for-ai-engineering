user_text = input("Enter a word or sentence: ")

reversed_text = user_text[::-1]

print("\nOriginal Text:", user_text)
print("Reversed Text:", reversed_text)



"""
This program takes a word or sentence from the user
and prints the original text along with its reversed version.

1. user_text = input("Enter a word or sentence: ")
   - The input() function asks the user to enter a word or sentence.
   - The entered text is stored in the variable user_text.

2. reversed_text = user_text[::-1]
   - This uses Python string slicing to reverse the text.
   - The [::-1] means:
       First colon  : Start from the beginning.
       Second colon : Continue to the end.
       -1           : Move backward one character at a time.
   - The reversed text is stored in reversed_text.

3. print("\nOriginal Text:", user_text)
   - Displays the original text entered by the user.
   - \n adds a blank line before displaying the result.

4. print("Reversed Text:", reversed_text)
   - Displays the reversed version of the original text.

Example:
   Input:  Hello World
   Output: dlroW olleH

Note:
   The original text remains unchanged.
   The program only creates a reversed copy of the text.
"""