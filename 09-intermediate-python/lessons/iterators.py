# Create a list
numbers = [10, 20, 30]

# Convert the list into an iterator
number_iterator = iter(numbers)

# Get values one at a time
print(next(number_iterator))
print(next(number_iterator))
print(next(number_iterator))

# Create another iterator
names = ["Rahim", "Karim"]

name_iterator = iter(names)

# Use a loop to process the iterator
for name in name_iterator:
    print(name)


# Explanation:
# 1. An iterable is an object that can provide its values one by one.
# 2. Lists, tuples, and strings are examples of iterables.
# 3. iter() converts an iterable into an iterator.
# 4. An iterator remembers its current position.
# 5. next() retrieves the next available value from an iterator.
# 6. Each call to next() moves the iterator forward.
# 7. After all values are used, another next() call raises StopIteration.
# 8. A for loop automatically handles the end of an iterator.
# 9. Iterators are useful when processing values one at a time.