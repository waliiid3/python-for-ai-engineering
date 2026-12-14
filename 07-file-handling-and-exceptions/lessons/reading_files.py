# Open the file in read mode
file = open("07-file-handling-and-exceptions/sample.txt", "r")

# Read the file content
content = file.read()

# Display the content
print(content)

# Close the file
file.close()