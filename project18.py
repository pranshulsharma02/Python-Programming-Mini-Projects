###   Libarary management system using file handling

class Library:

    def __init__(self, filename="books.txt"):
        self.filename = filename

    def add_book(self):
        book_id = input("Enter Book ID: ")
        title = input("Enter Book Title: ")
        author = input("Enter Author Name: ")

        with open(self.filename, "a") as file:
            file.write(f"{book_id},{title},{author},Available\n")

        print("Book Added Successfully!")

    def view_books(self):
        try:
            with open(self.filename, "r") as file:
                books = file.readlines()

                if not books:
                    print("No books available.")
                    return

                print("\n----- BOOK LIST -----")

                for book in books:
                    print(book.strip())

        except FileNotFoundError:
            print("No books found.")

    def search_book(self):
        title = input("Enter Book Title to Search: ")

        try:
            found = False

            with open(self.filename, "r") as file:
                for book in file:
                    if title.lower() in book.lower():
                        print("\nBook Found:")
                        print(book.strip())
                        found = True

            if not found:
                print("Book not found.")

        except FileNotFoundError:
            print("No books found.")

    def issue_book(self):
        book_id = input("Enter Book ID to Issue: ")

        try:
            updated_books = []
            found = False

            with open(self.filename, "r") as file:
                for book in file:
                    data = book.strip().split(",")

                    if data[0] == book_id and data[3] == "Available":
                        data[3] = "Issued"
                        found = True

                    updated_books.append(",".join(data) + "\n")

            with open(self.filename, "w") as file:
                file.writelines(updated_books)

            if found:
                print("Book Issued Successfully!")
            else:
                print("Book not available or not found.")

        except FileNotFoundError:
            print("No books found.")


library = Library()

while True:

    print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
    print("1. Add Book")
    print("2. View Books")
    print("3. Search Book")
    print("4. Issue Book")
    print("5. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        library.add_book()

    elif choice == "2":
        library.view_books()

    elif choice == "3":
        library.search_book()

    elif choice == "4":
        library.issue_book()

    elif choice == "5":
        print("Thank You!")
        break

    else:
        print("Invalid Choice!")