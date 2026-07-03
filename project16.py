##   BANK ACCOUNT SYSTEM 

class BankAccount:

    def __init__(self, account_number, holder_name, balance=0):
        self.account_number = account_number
        self.holder_name = holder_name
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"₹{amount} deposited successfully.")
        else:
            print("Invalid deposit amount.")

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid withdrawal amount.")
        elif amount > self.balance:
            print("Insufficient balance.")
        else:
            self.balance -= amount
            print(f"₹{amount} withdrawn successfully.")

    def check_balance(self):
        print(f"Current Balance: ₹{self.balance}")

    def display_account(self):
        print("\n----- Account Details -----")
        print("Account Number:", self.account_number)
        print("Account Holder:", self.holder_name)
        print("Balance:", self.balance)


# Create Account
acc_no = input("Enter Account Number: ")
name = input("Enter Account Holder Name: ")

account = BankAccount(acc_no, name)

while True:
    print("\n===== BANK ACCOUNT SYSTEM =====")
    print("1. Deposit Money")
    print("2. Withdraw Money")
    print("3. Check Balance")
    print("4. Display Account Details")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        amount = float(input("Enter amount to deposit: "))
        account.deposit(amount)

    elif choice == "2":
        amount = float(input("Enter amount to withdraw: "))
        account.withdraw(amount)

    elif choice == "3":
        account.check_balance()

    elif choice == "4":
        account.display_account()

    elif choice == "5":
        print("Thank you for using the Bank System!")
        break

    else:
        print("Invalid choice. Try again.") 