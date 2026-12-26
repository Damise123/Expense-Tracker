def add_expense(expenses, category, amount, date):
    expenses.append({"category": category, "amount": amount, "date": date})


def delete_expense(expenses, number):
    if 1 <= number <= len(expenses):
        expenses.pop(number - 1)
    else:
        print("Invalid expense number.")


def edit_expense(expenses, number, category, amount, date):
    if 1 <= number <= len(expenses):
        expenses[number - 1] = {"category": category, "amount": amount, "date": date}
    else:
        print("Invalid expense number.")


def search_expenses(expenses, category):
    category = category.strip().casefold()
    results = []
    for expense in expenses:
        if expense["category"].casefold() == category:
            results.append(expense)
    return results
