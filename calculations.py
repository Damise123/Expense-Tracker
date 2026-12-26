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

def total_by_month(expenses):
    totals={}
    for expense in expenses:
        time = expense.get("date") or "No date"
        month = time[:7]
        amount = expense["amount"]
        if month in totals:
            totals[month] += amount
        else:
            totals[month] = amount

    return totals