import json
from datetime import datetime

FILE_NAME = "expenses.json"
def load_expenses():
    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []
def save_expenses(expenses):
    with open(FILE_NAME, "w") as file:
        json.dump(expenses, file, indent=4)
def add_expense(expenses):
    name = input("Enter expense name: ")
    category = input("Enter category (Food, Travel, Shopping, etc.): ")

    try:
        amount = float(input("Enter amount: "))
    except ValueError:
        print("Invalid amount!")
        return

    date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    expense = {
        "name": name,
        "category": category,
        "amount": amount,
        "date": date
    }

    expenses.append(expense)
    save_expenses(expenses)

    print("Expense Added Successfully!")
def view_expenses(expenses):
    if not expenses:
        print("No expenses found.")
        return

    print("\n------ Expense List ------")

    for i, expense in enumerate(expenses, start=1):
        print(f"""
{i}. {expense['name']}
   Category : {expense['category']}
   Amount   : ₹{expense['amount']}
   Date     : {expense['date']}
        """)
def total_expense(expenses):
    total = sum(expense["amount"] for expense in expenses)

    print(f"\nTotal Expense = ₹{total}")
def delete_expense(expenses):
    view_expenses(expenses)

    if not expenses:
        return

    try:
        index = int(input("Enter expense number to delete: ")) - 1

        if 0 <= index < len(expenses):
            removed = expenses.pop(index)
            save_expenses(expenses)

            print(f"{removed['name']} deleted successfully.")
        else:
            print("Invalid number!")

    except ValueError:
        print("Please enter a valid number.")
def category_summary(expenses):
    summary = {}
    for expense in expenses:
        category = expense["category"]

        if category in summary:
            summary[category] += expense["amount"]
        else:
            summary[category] = expense["amount"]

    print("\n------ Category Summary ------")

    for category, amount in summary.items():
        print(f"{category}: ₹{amount}")
def main():
    expenses = load_expenses()

    while True:
        print("""
========= Expense Tracker =========

1. Add Expense
2. View Expenses
3. Total Expense
4. Delete Expense
5. Category Summary
6. Exit
""")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_expense(expenses)

        elif choice == "2":
            view_expenses(expenses)

        elif choice == "3":
            total_expense(expenses)

        elif choice == "4":
            delete_expense(expenses)

        elif choice == "5":
            category_summary(expenses)

        elif choice == "6":
            print("Thank You for Using Expense Tracker!")
            break

        else:
            print("Invalid Choice! Try Again.")
main()