
expenses = []

while True:
    print("\n----- DAILY EXPENSE TRACKER -----")
    print("1. Add Expense")
    print("2. List All Expenses")
    print("3. Show Summary")
    print("4. Quit")

    choice = input("Enter your choice from 1 to 4: ").strip()

    if choice == "1":
        # Add Expense

        description = input("Enter expense description: ").strip()

        if description == "":
            print("Description cannot be empty!")
            continue

        category = input("Enter expense category: ").strip()

        if category == "":
            print("Category cannot be empty!")
            continue

        try:
            amount = float(input("Enter expense amount: "))

        except ValueError:
            print("Please enter a valid numeric amount!")
            continue

        if amount <= 0:
            print("Amount must be greater than zero!")
            continue

        expense = {
            "description": description,
            "category": category,
            "amount": amount
        }

        expenses.append(expense)

        print("Expense added successfully!")

    elif choice == "2":
        if len(expenses) == 0:
            print("No expenses found!")
        else:
            print("\n----- ALL EXPENSES -----")

            for expense in expenses:
                print("Description:", expense["description"])
                print("Category:", expense["category"])
                print("Amount: ₹", format(expense["amount"], ".2f"))
                print("------------------------")

    elif choice == "3":

        if len(expenses) == 0:
            print("No expenses available for summary!")

        else:
            amounts = []

            for expense in expenses:
                amounts.append(expense["amount"])

            total = sum(amounts)
            highest = max(amounts)

            print("\n===== EXPENSE SUMMARY =====")
            print(f"Total Expenses: ₹{total:.2f}")
            print(f"Highest Expense: ₹{highest:.2f}")

    elif choice == "4":
        print("Thank you for using Expense Tracker!")
        print("Goodbye!")
        break

    else:
        print("Invalid choice! Please select between 1 and 4.")
