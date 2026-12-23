from calculations import total_by_category
from expenses import add_expense

expenses = []
items = int(input("How many items do you want to add:"))

for i in range(items):
        category = input("Enter the expense category: ")
        amount = int(input("Enter amount in cents: "))
        expenses.append({"category": category, "amount": amount})
print(expenses)

def total_by_category(expenses):
    totals={}
    for expense in expenses:
        category = expense["category"]
        amount = expense["amount"]
        if category in totals:
            totals[category] += amount
        else:
            totals[category] = amount
        
    

    return totals

result = total_by_category(expenses)
for category, amount in result.items():
    print(f"{category}: €{(amount/100):.2f}")
total = sum(result.values())/100
print(f"The total is €{total:.2f}")


