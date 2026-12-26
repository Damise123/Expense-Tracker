from datetime import datetime

import database
from calculations import total_by_category, total_by_month
from expenses import search_expenses


def get_positive_integer(prompt):
    while True:
        try:
            amount = int(input(prompt))
        except ValueError:
            print("Please enter a valid number.")
            continue

        if amount <= 0:
            print("Please enter a number greater than zero.")
            continue
        if amount > 2**63 - 1:
            print("That number is too large for SQLite.")
            continue
        return amount


def get_category(prompt):
    while True:
        category = input(prompt).strip().capitalize()
        if category:
            return category
        print("Category cannot be empty.")


def get_date(prompt):
    while True:
        try:
            date = datetime.strptime(input(prompt).strip(), "%Y-%m-%d")
        except ValueError:
            print("Please enter a real date as YYYY-MM-DD.")
            continue
        return date.date().isoformat()


def add_expenses():
    items = get_positive_integer("How many items do you want to add: ")
    for _ in range(items):
        category = get_category("Enter the expense category: ")
        date = get_date("Enter the date (YYYY-MM-DD): ")
        amount = get_positive_integer("Enter amount in cents: ")
        database.insert_expense(category, amount, date)


def show_summary(expenses):
    result = total_by_category(expenses)
    for category, amount in result.items():
        print(f"{category}: €{amount / 100:.2f}")
    total = sum(result.values()) / 100
    print(f"The total is €{total:.2f}")


def show_monthly_report(expenses):
    result = total_by_month(expenses)
    for month, amount in sorted(result.items()):
        print(f"{month}: €{amount / 100:.2f}")


def main():
    while True:
        print("\n=== Expense Tracker ===")
        print("1. Add expenses")
        print("2. View all expenses")
        print("3. View spending summary")
        print("4. Delete expense")
        print("5. Edit expense")
        print("6. Search by category")
        print("7. View monthly report")
        print("8. Exit")

        choice = input("Choose an option: ")
        if choice == "8":
            break
        if choice == "1":
            add_expenses()
            continue

        expenses = database.get_expenses()
        if choice == "2":
            show_expenses(expenses)
        elif choice == "3":
            show_summary(expenses)
        elif choice in ("4", "5"):
            action = "delete" if choice == "4" else "edit"
            if not expenses:
                print(f"No expenses to {action}.")
                continue

            show_expenses(expenses)
            expense_id = get_positive_integer(f"Enter the expense ID to {action}: ")
            current = next((item for item in expenses if item["id"] == expense_id), None)
            if current is None:
                print("Invalid expense ID.")
                continue

            if choice == "4":
                saved = database.delete_expense(expense_id, expected=current)
            else:
                category = get_category("New category: ")
                date = get_date("New date (YYYY-MM-DD): ")
                amount = get_positive_integer("New amount in cents: ")
                saved = database.edit_expense(expense_id, category, amount, date, expected=current)
            if saved:
                print("Expense deleted." if choice == "4" else "Expense updated.")
            else:
                print("That expense changed or was deleted. Review the list and try again.")
        elif choice == "6":
            category = input("Category to search for: ").strip()
            results = search_expenses(expenses, category)
            if results:
                show_expenses(results, numbered=False)
            else:
                print("No matching expenses found.")
        elif choice == "7":
            show_monthly_report(expenses)
        else:
            print("Invalid option. Please choose between 1 and 8.")


def show_expenses(expenses, numbered=True):
    for expense in expenses:
        prefix = f"{expense['id']}. " if numbered else ""
        amount = expense["amount"] / 100
        date = expense.get("date") or "No date"
        print(f"{prefix}{date} | {expense['category']} : €{amount:.2f}")


if __name__ == "__main__":
    try:
        main()
    finally:
        database.close_connection()
