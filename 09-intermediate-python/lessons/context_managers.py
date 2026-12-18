# Create a context manager using a class
class FileManager:

    def __init__(self, filename, mode):
        self.filename = filename
        self.mode = mode

    # Run when entering the with block
    def __enter__(self):
        self.file = open(self.filename, self.mode)
        return self.file

    # Run when leaving the with block
    def __exit__(self, exception_type, exception_value, traceback):
        self.file.close()


# Use the custom context manager
with FileManager("09-intermediate-python/sample.txt", "w") as file:
    file.write("Learning Python context managers.")


# Read the saved content
with open("09-intermediate-python/sample.txt", "r") as file:
    content = file.read()

print(content)


# Explanation:
# 1. A context manager manages resources such as files.
# 2. FileManager is a class that acts as a context manager.
# 3. __init__() stores the filename and file mode.
# 4. __enter__() runs when execution enters the with block.
# 5. open() opens the file and stores it in self.file.
# 6. return self.file makes the opened file available inside the with block.
# 7. __exit__() runs when execution leaves the with block.
# 8. self.file.close() closes the opened file.
# 9. The with statement uses __enter__() and __exit__() automatically.
# 10. Python's built-in file context manager already handles this for normal
#     file operations; this lesson demonstrates how one can be created.