from expenses import add_expense

expenses = []
add_expense(expenses, "Coffee", 300, "2026-01-05")
assert expenses == [{"category": "Coffee", "amount": 300, "date": "2026-01-05"}]
