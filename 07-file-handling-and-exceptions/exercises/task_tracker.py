filename = "07-file-handling-and-exceptions/tasks.txt"

print("===== Task Tracker =====")
print("1. Add a task")
print("2. View all tasks")
print("3. Exit")

while True:
    choice = input("\nChoose an option: ")

    if choice == "1":
        # Ask for a new task
        task = input("Enter your task: ")

        # Save the task
        with open(filename, "a") as file:
            file.write(task + "\n")

        print("Task added successfully!")

    elif choice == "2":
        try:
            # Read all saved tasks
            with open(filename, "r") as file:
                tasks = file.readlines()

            print("\nYour Tasks:")

            for task in tasks:
                print("-", task.strip())

        except FileNotFoundError:
            print("No tasks found. Add a task first.")

    elif choice == "3":
        print("Goodbye!")
        break

    else:
        print("Invalid option. Please try again.")

# Explanation:
# 1. filename stores the location of our task file.
# 2. while True keeps the application running.
# 3. The user chooses whether to add, view, or exit.
# 4. Option 1 saves a new task using append mode.
# 5. Option 2 reads all saved tasks from the file.
# 6. readlines() returns the tasks as a list.
# 7. strip() removes extra whitespace and newline characters.
# 8. FileNotFoundError handles the case where no task file exists.
# 9. Option 3 uses break to stop the loop.