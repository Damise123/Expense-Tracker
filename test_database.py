import sqlite3
import database

connection = sqlite3.connect(":memory:")

database.create_table(connection)

expenses = database.get_expenses(connection)

assert expenses == []

database.insert_expense("Food", 500, "2026-12-26", db=connection)

expenses = database.get_expenses(connection)
assert expenses == [{"id": 1, "category": "Food", "amount": 500, "date": "2026-12-26"}]

database.edit_expense(1, "Groceries", 600, "2026-12-27", db=connection)
expenses = database.get_expenses(connection)
assert expenses == [{"id": 1, "category": "Groceries", "amount": 600, "date": "2026-12-27"}]

database.delete_expense(999, db=connection)
expenses = database.get_expenses(connection)
assert expenses == [{"id": 1, "category": "Groceries", "amount": 600, "date": "2026-12-27"}]

database.delete_expense(1, db=connection)
expenses = database.get_expenses(connection)
assert expenses == []

database.insert_expense("Food", 500, "2026-12-26", db=connection)
database.insert_expense("Food", 500, "2026-12-26", db=connection)

expenses = database.get_expenses(connection)

assert expenses == [
    {"id": 2, "category": "Food", "amount": 500, "date": "2026-12-26"},
    {"id": 3, "category": "Food", "amount": 500, "date": "2026-12-26"}
]

connection.close()