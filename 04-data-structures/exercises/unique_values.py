
user_input = input("Enter numbers separated by spaces: ")

numbers = [int(value) for value in user_input.split()]

unique_numbers = set(numbers)

print("\nOriginal Numbers:", numbers)
print("Unique Numbers:", unique_numbers)
print("Number of Original Values:", len(numbers))
print("Number of Unique Values:", len(unique_numbers))

duplicate_count = len(numbers) - len(unique_numbers)

print("Number of Duplicate Occurrences:", duplicate_count)

print("\nSorted Unique Numbers:", sorted(unique_numbers))


"""
==========================================
STEP-BY-STEP EXPLANATION
==========================================

STEP 1:
input() collects a sequence of numbers from the user.

The user can enter something like:
10 20 10 30 20 40


STEP 2:
split() separates the entered string wherever
whitespace appears.

The result is a list of strings:
["10", "20", "10", "30", "20", "40"]


STEP 3:
List comprehension processes every value.

int(value) converts each string into an integer.

The result becomes:
[10, 20, 10, 30, 20, 40]


STEP 4:
set(numbers) converts the list into a set.

Sets automatically remove duplicate values.

The result contains:
{10, 20, 30, 40}


STEP 5:
print() displays the original list and
the set containing unique values.


STEP 6:
len(numbers) counts all original values.

len(unique_numbers) counts distinct values.


STEP 7:
Subtracting the unique count from the original count
calculates the number of duplicate occurrences.

Example:
6 - 4 = 2


STEP 8:
sorted() returns a new list containing
the unique numbers in ascending order.


IMPORTANT CONCEPT:
A set is useful when duplicate values should be removed.

However, a set does not guarantee the original order.

sorted() is used when ordered output is required.
"""
