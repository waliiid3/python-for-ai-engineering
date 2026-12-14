# Ask the user for a filename
filename = input("Enter the filename: ")

try:
    # Open the file in read mode
    with open(filename, "r") as file:
        content = file.read()

    # Display the file content
    print("\nFile content:")
    print(content)

except FileNotFoundError:
    print("Error: File not found.")

# Explanation:
# 1. input() asks the user to enter a filename.
# 2. try allows us to run code that might cause an error.
# 3. open() opens the selected file in read mode.
# 4. read() reads all the content from the file.
# 5. with automatically closes the file after reading.
# 6. except FileNotFoundError handles the situation
#    where the requested file does not exist.