

expenses = [
    {"category": "Transport", "amount": 220},
    {"category": "Food", "amount": 650},
    {"category": "Transport", "amount": 180},
]

total = 0

totals={}

for expense in expenses:
    total = total + expense["amount"]
    category = expense["category"]
    amount = category["amount"]
    print(expense["category"], ":", expense["amount"])

print(f"total of expense is {total} ")

