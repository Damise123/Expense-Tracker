from calculations import total_by_category
from expenses import add_expense
from storage import save_expenses, load_expenses

expenses = load_expenses()
items = int(input("How many items do you want to add:"))

for i in range(items):
        category = input("Enter the expense category: ")
        amount = int(input("Enter amount in cents: "))
        add_expense(expenses, category, amount)
print(expenses)



result = total_by_category(expenses)
for category, amount in result.items():
    print(f"{category}: €{(amount/100):.2f}")
total = sum(result.values())/100
print(f"The total is €{total:.2f}")

save_expenses(expenses)
