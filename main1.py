
expenses = []

print("===== Expense Tracker =====")
print("1. Add Expense")
print("2. View Expense")
print("3. Total Spending")
print("4. Search by Category")
print("5. Delete the Expense")
print("6. Exit")

while True:
    Choice = input("\nChoose the option: ")

    if Choice == "1":

        name = input("Enter the name: ")
        amount = float(input("Enter the amount: "))
        category = input("Enter the category: ")

        expense = {
            "name": name,
            "amount": amount,
            "category": category
        }

        expenses.append(expense)
        print("Expense added successfully!")

    elif Choice == "2":

        if len(expenses) == 0:
            print("No expense recorded.")
        else:
            print("\n---- Your Expenses ----")

            for expense in expenses:
                print(
                    f"Name: {expense['name']} - "
                    f"Amount: {expense['amount']} - "
                    f"Category: {expense['category']}"
                )

    elif Choice == "3":

        total = 0

        for expense in expenses:
            total += expense["amount"]

        print(f"Total spending: {total}")

    elif Choice == "4":

        search = input("Enter category: ")

        found = False

        for expense in expenses:
            if expense["category"].lower() == search.lower():
                print(expense["name"], expense["amount"])
                found = True

        if not found:
            print("Category not found!")

    elif Choice == "5":

        name = input("Enter expense name to delete: ")

        found = False

        for expense in expenses:
            if expense["name"].lower() == name.lower():
                expenses.remove(expense)
                print("Expense deleted!")
                found = True
                break

        if not found:
            print("Not found!")

    elif Choice == "6":

        print("Thank you!")
        break

    else:
        print("Invalid choice!")
