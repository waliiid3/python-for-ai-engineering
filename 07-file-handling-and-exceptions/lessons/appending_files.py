# Open the file in append mode
file = open("07-file-handling-and-exceptions/message.txt", "a")

# Add new content without deleting existing content
file.write("\nWe are now learning appending.")

# Close the file
file.close()

print("New content added successfully!")