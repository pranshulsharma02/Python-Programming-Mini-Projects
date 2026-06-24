##########    EXPENSE TRACKER  #############
FILE = "expenses.txt"
def add_expense():
    try:
        category = input("Category: ")
        amount = float(input("Amount: "))
        
        with open(FILE, "a") as file:
            file.write(f"{category},{amount}\n")    
        print("Expense Added!")
    except ValueError:
        print("Invalid amount!")
          
def summary():
    totals = {}
    
    try:
        with open(FILE, "r") as file:
            for line in file:
            
                category, amount = line.strip().split(",")
                totals[category] = totals.get(category, 0) + float(amount)

        print("\nExpense Summary")
        for cat, total in totals.items():
            print(cat, ":", total)
        
    except FileNotFoundError:
        print("No expense file found!")
     
while True:
    print("\n1. Add Expense")
    print("2. View Summary")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_expense()
    elif choice == "2":
        summary()
    elif choice == "3":
        break
    else:
        print("Invalid choice!")