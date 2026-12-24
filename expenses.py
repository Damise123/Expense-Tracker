
def add_expense(expenses, category, amount,date):
    expenses.append({"category": category, "amount": amount, "date":date})

def delete_expense(expenses, number):
    if number >= 1 and number <= len(expenses):
        expenses.pop(number-1)
    else: 
        print("Invalid expense number.")
def edit_expense(expenses, number, category, amount,date):
    if number >= 1 and number <= len(expenses):
        expenses[number-1] = {"category": category, "amount": amount, "date" : date}
    else: 
        print("Invalid expense number.")

def search_expenses(expenses, category):
    results = []
    for expense in expenses:
        if expense["category"].lower() == category.lower():
            results.append(expense)
    return results



