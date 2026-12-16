from datetime import datetime
import json
import os

FILE_NAME = "expenses.json"

if os.path.exists(FILE_NAME):
    with open(FILE_NAME, "r") as file:
        expenses = json.load(file)
else:
    expenses = []

def save_expenses():
    with open(FILE_NAME, "w") as file:
        json.dump(expenses, file, indent=4)


print("===== PERSONAL EXPENSE TRACKER =====")

while True:

    print("\n1. Add Expense")
    print("2. View Expenses")
    print("3. Total Expenses")
    print("4. Delete Expenses")
    print("5. Monthly Expense Report")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":

        name = input("Enter expense name: ")
        amount = float(input("Enter amount: "))
        category =input("Enter expense category (Food/Travel/Shopping/Education):")
        expenses.append({
            "name": name,
            "amount": amount,
            "category": category,
            "date":datetime.now().strftime("%Y-%m-%d")
        })

        save_expenses()

        print("Expense added successfully!")

    elif choice == "2":

        print("\nYour Expenses:")

        for expense in expenses:
            print(expense["name"], "-", expense["amount"],"-",
                expense["category"])

    elif choice == "3":

        total = 0

        for expense in expenses:
            total += expense["amount"]

        print("Total Expenses: Rs.", total)

    elif choice == "4":

        print("\nYour Expenses:")

        for i, expense in enumerate(expenses):
            print(i + 1, expense["name"], "-", expense["amount"])

        if expenses:
            delete_num = int(input("Enter expense number to delete: "))

            if 1 <= delete_num <= len(expenses):
                removed = expenses.pop(delete_num - 1)
                save_expenses()
                print(removed["name"], "deleted successfully!")
            else:
                print("Invalid expense number!")

    elif choice =="5":

        month = input("Enter month (YYYY-MM): ")

        monthly_total = 0

        print("\n===== MONTHLY EXPENSE REPORT =====")

        for expense in expenses:

            if expense["date"].startswith(month):

                print(
                    expense["name"],
                    "- Rs.", expense["amount"],
                    "-", expense["category"]
                    )
                
                monthly_total += expense["amount"]

                print("Monthly Total: Rs.", monthly_total)

    elif choice =="6":

                
                print("Thank you for using Expense Tracker!")
                break

    else:
        print("Invalid choice! Try again.")