

expenses = [
    {"category": "Transport", "amount": 220},
    {"category": "Food", "amount": 650},
    {"category": "Transport", "amount": 180},
]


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
total = sum(result.values())/100
print(f"The total is €{total:.2f}")


