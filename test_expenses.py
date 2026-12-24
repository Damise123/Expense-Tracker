from expenses import add_expense, delete_expense, edit_expense, search_expenses

expenses = []
add_expense(expenses, "Coffee", 300, "2026-01-05")
add_expense(expenses, "Transport", 200, "2026-01-20")
assert expenses == [{"category": "Coffee", "amount": 300, "date": "2026-01-05"},{"category": "Transport", "amount": 200, "date": "2026-01-20"}]


expenses = [
    {"category": "Coffee", "amount": 300, "date": "2026-01-05"},
    {"category": "Transport", "amount": 200, "date": "2026-01-20"}
]
delete_expense(expenses, 1)
assert expenses == [{"category": "Transport", "amount": 200, "date": "2026-01-20"}]
delete_expense(expenses, 2)
assert expenses == [{"category": "Transport", "amount": 200, "date": "2026-01-20"}]

expenses = [
    {"category": "Coffee", "amount": 300, "date": "2026-01-05"},
    {"category": "Transport", "amount": 200, "date": "2026-01-20"}
]
edit_expense(expenses, 2, "Groceries", 850, "2026-01-21")


assert(expenses) ==[{"category": "Coffee", "amount": 300, "date": "2026-01-05"}, {"category": "Groceries", "amount": 850, "date": "2026-01-21"}]

edit_expense(expenses, 3, "Rent", 900, "2026-01-25")
assert(expenses) ==[{"category": "Coffee", "amount": 300, "date": "2026-01-05"}, {"category": "Groceries", "amount": 850, "date": "2026-01-21"}]

expenses = [
    {"category": "Coffee", "amount": 300, "date": "2026-01-05"},
    {"category": "Transport", "amount": 200, "date": "2026-01-20"},
    {"category": "Coffee", "amount": 400, "date": "2026-02-03"}
]
results = search_expenses(expenses, "coffee")
assert results == [{"category": "Coffee", "amount": 300, "date": "2026-01-05"}, {"category": "Coffee", "amount": 400, "date": "2026-02-03"}]
assert search_expenses(expenses, "Rent") == []


