# Open a file using the with statement
with open("07-file-handling-and-exceptions/with_example.txt", "w") as file:
    file.write("Learning the with statement in Python.")

# The file is automatically closed after the with block
print("File saved successfully!")

# Read the file
with open("07-file-handling-and-exceptions/with_example.txt", "r") as file:
    content = file.read()

print("File content:")
print(content)