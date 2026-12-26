"""Summaries in integer cents, including older records without dates."""


def total_by_category(expenses):
    totals = {}
    for expense in expenses:
        category = expense["category"]
        totals[category] = totals.get(category, 0) + expense["amount"]
    return totals


def total_by_month(expenses):
    totals = {}
    for expense in expenses:
        date = expense.get("date")
        month = date[:7] if date else "No date"
        totals[month] = totals.get(month, 0) + expense["amount"]
    return totals
