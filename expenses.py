
def add_expense(expenses, category, amount):
    expenses.append({"category": category, "amount": amount})

def delete_expense(expenses, number):
    if number >= 1 and number <= len(expenses):
        expenses.pop(number-1)
    else: 
        print("Invalid expense number.")
