import sqlite3

import database

connection = sqlite3.connect(":memory:")

database.create_table(connection)
connection.execute("PRAGMA reverse_unordered_selects = ON")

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

# A stale form must not overwrite or delete a more recent change.
original = expenses[0]
changed = database.edit_expense(2, "Bus", 220, db=connection, expected=original)
assert changed
changed = database.edit_expense(2, "Tea", 100, db=connection, expected=original)
assert not changed
changed = database.delete_expense(2, db=connection, expected=original)
assert not changed
changed = database.edit_expense(999, "Tea", 100, db=connection)
assert not changed
updated, untouched = database.get_expenses(connection)
assert updated == {"id": 2, "category": "Bus", "amount": 220, "date": None}
assert untouched == expenses[1]

# A row with a missing date can still be deleted.
changed = database.delete_expense(2, db=connection, expected=updated)
assert changed
assert database.get_expenses(connection) == [untouched]
connection.close()