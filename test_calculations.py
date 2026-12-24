from calculations import total_by_month,total_by_category

expenses = [
    {"category": "Coffee", "amount" : 300 , "date" : "2026-01-05"},
    {"category": "Transport", "amount" : 200 , "date" : "2026-01-20"},
    {"category": "Snacks", "amount": 150},
    {"category": "Coffee", "amount" : 400 , "date" : "2026-02-03"}
]

total = total_by_month(expenses)
assert(total) == {'2026-01': 500, 'No date': 150, '2026-02': 400}


totally = total_by_category(expenses)
assert(totally) == {'Coffee': 700, 'Transport': 200, 'Snacks': 150}