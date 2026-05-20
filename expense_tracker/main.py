import json
from datetime import datetime

FILE = "expenses.json"


def load_expenses():
    try:
        with open(FILE, "r") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def save_expenses(expenses):
    with open(FILE, "w") as f:
        json.dump(expenses, f, indent=4)


def add_expense():
    expenses = load_expenses()

    try:
        amount = float(input("Amount: ₹"))
    except ValueError:
        print("Invalid amount.")
        return

    category = input("Category: ")
    description = input("Description: ")

    expense = {
        "id": len(expenses) + 1,
        "amount": amount,
        "category": category,
        "description": description,
        "date": datetime.now().strftime("%Y-%m-%d")
    }

    expenses.append(expense)
    save_expenses(expenses)

    print("\nExpense added successfully.")


def view_expenses():
    expenses = load_expenses()

    if not expenses:
        print("\nNo expenses found.")
        return

    print("\n--- Expense List ---")

    for exp in expenses:
        print(
            f"ID: {exp['id']} | "
            f"₹{exp['amount']} | "
            f"{exp['category']} | "
            f"{exp['description']} | "
            f"{exp['date']}"
        )


def total_expense():
    expenses = load_expenses()

    total = sum(exp["amount"] for exp in expenses)

    print(f"\nTotal Spent: ₹{total}")


def delete_expense():
    expenses = load_expenses()

    if not expenses:
        print("\nNo expenses to delete.")
        return

    try:
        expense_id = int(input("Enter Expense ID to delete: "))
    except ValueError:
        print("Invalid ID.")
        return

    updated_expenses = [exp for exp in expenses if exp["id"] != expense_id]

    if len(updated_expenses) == len(expenses):
        print("Expense ID not found.")
        return

    save_expenses(updated_expenses)

    print("Expense deleted successfully.")


def main():
    while True:
        print("\n===== Expense Tracker =====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Total Expense")
        print("4. Delete Expense")
        print("5. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            total_expense()
        elif choice == "4":
            delete_expense()
        elif choice == "5":
            print("Exiting...")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
