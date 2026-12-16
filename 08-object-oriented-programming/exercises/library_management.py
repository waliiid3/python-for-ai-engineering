# Create a Book class
class Book:

    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.is_available = True

    # Display book information
    def display_information(self):
        print("Title:", self.title)
        print("Author:", self.author)

        if self.is_available:
            print("Status: Available")
        else:
            print("Status: Borrowed")


# Create a Library class
class Library:

    def __init__(self):
        self.books = []

    # Add a book to the library
    def add_book(self, book):
        self.books.append(book)
        print("Book added successfully.")

    # Display all books
    def display_books(self):
        if len(self.books) == 0:
            print("No books available.")
            return

        for book in self.books:
            book.display_information()
            print()

    # Borrow a book
    def borrow_book(self, title):
        for book in self.books:

            if book.title.lower() == title.lower():

                if book.is_available:
                    book.is_available = False
                    print("Book borrowed successfully.")
                else:
                    print("This book is already borrowed.")

                return

        print("Book not found.")


# Create a library object
library = Library()

# Create book objects
book1 = Book("Python Basics", "John Smith")
book2 = Book("Learning OOP", "David Brown")

# Add books to the library
library.add_book(book1)
library.add_book(book2)

print()

# Display all books
library.display_books()

# Borrow a book
library.borrow_book("Python Basics")

print()

# Display updated book information
library.display_books()


# Explanation:
# 1. Book represents an individual book in the library.
# 2. The Book constructor stores the title and author.
# 3. is_available tracks whether the book can be borrowed.
# 4. display_information() displays the book's details.
# 5. Library represents the entire library.
# 6. self.books is an empty list that stores Book objects.
# 7. add_book() adds a Book object to the list.
# 8. append() adds a new item to the end of a list.
# 9. display_books() loops through all stored books.
# 10. borrow_book() searches for a book using its title.
# 11. lower() makes the title comparison case-insensitive.
# 12. If the book is available, its status becomes False.
# 13. False means the book has been borrowed.
# 14. return stops the method after the matching book is found.
# 15. If no matching book exists, the method displays Book not found.
# 16. The Library object contains Book objects.
# 17. This is an example of composition.