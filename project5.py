#########SHOPPING CART#########
cart = []
categories = set()
prices = {}

while True:
    print("\n--- Shopping Cart ---")
    print("1. Add Item")
    print("2. Remove Item")
    print("3. Show Cart")
    print("4. Total Bill")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        item = input("Enter item name: ")
        category = input("Enter category: ")
        price = float(input("Enter price: "))

        cart.append(item)
        categories.add(category)
        prices[item] = price
        
        print("Item added successfully!")

    elif choice == "2":
        item = input("Enter item to remove: ")
    
        if item in cart:
            cart.remove(item)
            del prices[item]
            print("Item removed!")
        else:
            print("Item not found!")

    elif choice == "3":
        print("\nItems in Cart:", cart)
        print("Unique Categories:", categories)
        print("Item Prices:", prices)

    elif choice == "4":
        total = sum(prices.values())
        print("Total Bill =", total)

    elif choice == "5":
        print("Thank you for shopping!")
        break

    else:
        print("Invalid choice!")

