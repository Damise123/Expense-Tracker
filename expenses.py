
def add_expense(expenses, category, amount):
    expenses.append({"category": category, "amount": amount})

def delete_expense(expenses, number):
    if number >= 1 and number <= len(expenses):
        expenses.pop(number-1)
    else: 
        print("Invalid expense number.")
def edit_expense(expenses, number, category, amount):
    if number >= 1 and number <= len(expenses):
        expenses[number-1] = {"category": category, "amount": amount}
    else: 
        print("Invalid expense number.")
