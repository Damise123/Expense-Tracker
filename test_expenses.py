from expenses import add_expense, delete_expense, edit_expense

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

expenses = [
    {"category": "Coffee", "amount": 300, "date": "2026-01-05"},
    {"category": "Transport", "amount": 200, "date": "2026-01-20"}
]
edit_expense(expenses, 2, "Groceries", 850, "2026-01-21")

assert(expenses) ==[{"category": "Coffee", "amount": 300, "date": "2026-01-05"}, {"category": "Groceries", "amount": 850, "date": "2026-01-21"}]
