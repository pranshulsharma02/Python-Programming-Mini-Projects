### password generator and validator

import random
import string

class PasswordManager:

    def __init__(self, filename="passwords.txt"):
        self.filename = filename

    def generate_password(self, length):
        characters = (
            string.ascii_letters +
            string.digits +
            string.punctuation
        )

        password = ""

        for _ in range(length):
            password += random.choice(characters)

        print("\nGenerated Password:", password)

        with open(self.filename, "a") as file:
            file.write(password + "\n")

        print("Password saved successfully!")

    def validate_password(self, password):

        if len(password) < 8:
            return "Weak Password (Minimum 8 characters required)"

        has_upper = False
        has_lower = False
        has_digit = False
        has_special = False

        for ch in password:

            if ch.isupper():
                has_upper = True

            elif ch.islower():
                has_lower = True

            elif ch.isdigit():
                has_digit = True

            elif ch in string.punctuation:
                has_special = True

        if has_upper and has_lower and has_digit and has_special:
            return "Strong Password"

        return "Medium Password"

    def view_passwords(self):

        try:
            with open(self.filename, "r") as file:

                print("\n----- SAVED PASSWORDS -----")

                for password in file:
                    print(password.strip())

        except FileNotFoundError:
            print("No passwords saved yet.")


manager = PasswordManager()

while True:

    print("\n===== PASSWORD MANAGER =====")
    print("1. Generate Password")
    print("2. Validate Password")
    print("3. View Saved Passwords")
    print("4. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":

        length = int(input("Enter Password Length: "))
        manager.generate_password(length)

    elif choice == "2":

        password = input("Enter Password: ")
        print(manager.validate_password(password))

    elif choice == "3":

        manager.view_passwords()

    elif choice == "4":

        print("Program Closed.")
        break

    else:
        print("Invalid Choice!")