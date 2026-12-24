from datetime import datetime

from calculations import total_by_category, total_by_month
from expenses import add_expense, delete_expense, edit_expense, search_expenses
from storage import save_expenses, load_expenses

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
        return date.strftime("%Y-%m-%d")


def add_expenses(expenses):
    items = get_positive_integer("How many items do you want to add: ")
    for i in range(items):
        category = get_category("Enter the expense category: ")
        date = get_date("Enter the date (YYYY-MM-DD): ")
        amount = get_positive_integer("Enter amount in cents: ")
        add_expense(expenses, category, amount,date)
    save_expenses(expenses)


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
 
    expenses = load_expenses()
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
        elif choice == "1":
            add_expenses(expenses)
        elif choice == "2":
            show_expenses(expenses)
        elif choice == "3":
            show_summary(expenses)
        elif choice == "4":
            show_expenses(expenses)
            if not expenses:
                print("No expenses to delete.")
            else:
                deletion = get_positive_integer("Which Expense do you want to delete: ")
                delete_expense(expenses, deletion)
                save_expenses(expenses)
        elif choice == "5":
            if not expenses:
                print("No expenses to edit.")
                continue

            show_expenses(expenses)
            number = get_positive_integer("Which expense do you want to edit? ")
            if number > len(expenses):
                print("Invalid expense number.")
                continue

            category = get_category("New category: ")
            date = get_date("New date (YYYY-MM-DD): ")
            amount = get_positive_integer("New amount in cents: ")
            edit_expense(expenses, number, category, amount, date)
            save_expenses(expenses)
            print("Expense updated.")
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
    for index, expense in enumerate(expenses, start=1):
        prefix = f"{index}. " if numbered else ""
        amount = expense["amount"] / 100
        date = expense.get("date", "No date")
        print(f"{prefix}{date} | {expense['category']} : €{amount:.2f}")


if __name__ == "__main__":
    main()
