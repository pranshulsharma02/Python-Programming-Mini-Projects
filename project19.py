### expenxe tacker using file handling  

class ExpenseTracker:

    def __init__(self, filename="expenses.txt"):
        self.filename = filename

    def add_expense(self):
        date = input("Enter Date (DD-MM-YYYY): ")
        category = input("Enter Category: ")
        amount = float(input("Enter Amount: "))

        with open(self.filename, "a") as file:
            file.write(f"{date},{category},{amount}\n")

        print("Expense Added Successfully!")

    def view_expenses(self):
        try:
            with open(self.filename, "r") as file:
                expenses = file.readlines()

                if not expenses:
                    print("No expenses found.")
                    return

                print("\n----- ALL EXPENSES -----")
                for expense in expenses:
                    print(expense.strip())

        except FileNotFoundError:
            print("No expense records found.")

    def total_expense(self):
        total = 0

        try:
            with open(self.filename, "r") as file:
                for expense in file:
                    data = expense.strip().split(",")
                    total += float(data[2])

            print(f"\nTotal Expense = ₹{total}")

        except FileNotFoundError:
            print("No expense records found.")


tracker = ExpenseTracker()

while True:

    print("\n===== EXPENSE TRACKER =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Calculate Total Expense")
    print("4. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        tracker.add_expense()

    elif choice == "2":
        tracker.view_expenses()

    elif choice == "3":
        tracker.total_expense()

    elif choice == "4":
        print("Thank You!")
        break

    else:
        print("Invalid Choice!")