#####  5  contact book   ####
contacts = {}
numbers = set()

while True:
    print("\n= CONTACT BOOK =")
    print("1. Add Contact")
    print("2. Search Contact")
    print("3. Update Contact")
    print("4. Delete Contact")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        name = input("Enter name: ")
        number = input("Enter number: ")

        if number in numbers:
            print("Duplicate number not allowed!")
        else:
            contacts[name] = number
            numbers.add(number)
            print("Contact added")

    elif choice == "2":
        name = input("Enter name: ")

        if name in contacts:
            print("Number:", contacts[name])
        else:
            print("Contact not found")

    elif choice == "3":
        name = input("Enter name: ")

        if name in contacts:
            old_number = contacts[name]
            new_number = input("Enter new number: ")

            if new_number in numbers:
                print("Duplicate number!")
            else:
                numbers.remove(old_number)
                contacts[name] = new_number
                numbers.add(new_number)
                print("Contact updated")
        else:
            print("Contact not found")

    elif choice == "4":
        name = input("Enter name: ")

        if name in contacts:
            numbers.remove(contacts[name])
            del contacts[name]
            print("Contact deleted")
        else:
            print("Contact not found")

    elif choice == "5":
        print("Exiting Contact Book...")
        break

    else:
        print("Invalid choice")

print("Final Contacts:", contacts)
