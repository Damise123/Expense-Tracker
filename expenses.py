
def add_expense(expenses, category, amount):
    expenses.append({"category": category, "amount": amount})
def delete_expense(expenses, number):
    expenses.pop(number-1)