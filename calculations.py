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