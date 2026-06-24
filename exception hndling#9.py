##########################    MINI PROJECTS 2    ##################
# project 9->>
# library book management system-add remove search books stored in csvfile using file handling function for each operation by except for file and not found error.

##project10->>
# expense tracker-->>log daily expense in a txt file readand summarize by categories using function handles invalid input via exception handling

## project 11->>
# student grade file manager-->read student data from csv computer grade using function ,writes updated result back tol a new csv file

##project12->>
# password generator & validator-->>genrates random strong password using random and string modules validates user entered password with custom exception if rules  or not



#### 9 ########## LIBRARY BOOK MANAGEMENT SYSTEM ############
filename="books.csv"
def add_book():
    try:
        book_id = input("enter book ID:")
        title = input("enter Book Title: ")
        author = input("enter author name: ")
        with open(filename, "a", encoding="utf-8") as file:
            file.write(f"{book_id},{title},{author}\n")
            print("book added successfully")
    except FileNotFoundError:
        print(f"Error: file {filename} not found.")
    except Exception as e:
        print("An error occurred while adding the book:", e)
    
def remove_book():
    try:
        book_id = input("enter book ID to remove: ")
        with open(filename, "r", encoding="utf-8") as file:
            lines = file.readlines()
        found = False
        with open(filename, "w", encoding="utf-8") as file:
            for line in lines:
                parts = line.strip().split(",")
                if parts and parts[0] == book_id:
                    found = True
                    continue
                file.write(line)
        if not found:
            print("Book ID not found.")
            return
        print("book removed successfully")
    except FileNotFoundError:
        print(f"Error: file {filename} not found.")
    except Exception as e:
        print("An error occurred while removing the book:", e)
    
def search_file():
    try:
        book_id = input("enter book ID to search: ")
        with open(filename, "r", encoding="utf-8") as file:
            for line in file:
                parts = line.strip().split(",")
                if parts and parts[0] == book_id:
                    title = parts[1] if len(parts) > 1 else ""
                author = parts[2] if len(parts) > 2 else ""
                print(f"Book found - ID: {parts[0]}, Title: {title}, Author: {author}")
                return
        print("Book ID not found.")
    except FileNotFoundError:
        print(f"Error: file {filename} not found.")
    except Exception as e:
        print("An error occurred while searching for the book:", e)
      
def menu():
    try:
        while True:
            print("\nLibrary Book Management System")
            print("1. Add book")
            print("2. Remove book")
            print("3. Search book")
            print("4. Exit")
            choice = input("Enter your choice (1-4): ")
            if choice == '1':
                add_book()
            elif choice == '2':
                remove_book()
            elif choice == '3':
                search_file()
            elif choice == '4':
                print("Exiting...")
                break
            else:
                print("Invalid choice. Please enter 1-4.")
    except KeyboardInterrupt:
        print("\nExiting...")
    except Exception as e:
        print("An unexpected error occurred in menu:", e)

if __name__ == '__main__':
    menu()

        
        
    
    
        