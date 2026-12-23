

expenses = [
    {"category": "Transport", "amount": 220},
    {"category": "Food", "amount": 650},
    {"category": "Transport", "amount": 180},
]

total = 0

totals={}

for expense in expenses:
    category = expense["category"]
    amount = expense["amount"]
    total = total + amount
    
    print(category, ":", amount)

print(f"total of expense is {total} ")

