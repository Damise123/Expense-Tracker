from calculations import total_by_category
from expenses import add_expense, delete_expense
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


def add_expenses(expenses):
    items = get_positive_integer("How many items do you want to add: ")
    for i in range(items):
        category = input("Enter the expense category: ")
        amount = get_positive_integer("Enter amount in cents: ")
        add_expense(expenses, category, amount)
    save_expenses(expenses)


def show_summary(expenses):
    result = total_by_category(expenses)
    for category, amount in result.items():
        print(f"{category}: €{amount / 100:.2f}")
    total = sum(result.values()) / 100
    print(f"The total is €{total:.2f}")

def main():
 
    expenses = load_expenses()
    while True:
        print("\n=== Expense Tracker ===")
        print("1. Add expenses")
        print("2. View all expenses")
        print("3. View spending summary")
        print("4. Delete expense")
        print("5. Exit")

        choice = input("Choose an option: ")
        if choice == "5":
            break
        elif choice == "1":
            add_expenses(expenses)
        elif choice == "2":
           show_expenses(expenses)
        elif choice == "3":
            show_summary(expenses)
        elif choice =="4":
            show_expenses(expenses)
            if not expenses:
                print("No expenses to delete.")
            else:
                    
                deletion = get_positive_integer("Which Expense do you want to delete: ")
                delete_expense(expenses, deletion)
                save_expenses(expenses)
        else: 
            print("Invalid option. Please choose between 1 and 5.")

def show_expenses(expenses):
     for index, expense in enumerate(expenses, start=1):
                    amount = expense["amount"]/100
                    print(f"{index}. {expense["category"]} : €{amount:.2f}")
if __name__ == "__main__":
    main()