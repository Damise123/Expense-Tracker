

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
    total += amount
    if category in totals:
        totals[category] += amount
    else:
        totals[category] = amount
    
    print(category, ":", amount)

print(f"total of expense is {total} ")
print(totals)


def total_by_category(expenses):
    totals={}
    for expense in expenses:
        category = expense["category"]
        amount = expense["amount"]
        if category in totals:
            totals[category] += amount
        else:
            totals[category] = amount
        
    

    return totals

result = total_by_category(expenses)
print(result)