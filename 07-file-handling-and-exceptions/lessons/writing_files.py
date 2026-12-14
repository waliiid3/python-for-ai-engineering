# Open a file in write mode
file = open("07-file-handling-and-exceptions/message.txt", "w")

# Write multiple lines
file.write("Welcome to Python!\n")
file.write("We are learning file handling.\n")
file.write("This is our writing lesson.")

# Close the file
file.close()

print("Data written successfully!")