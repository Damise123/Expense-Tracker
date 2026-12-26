"""SQLite storage shared by the terminal and the local website."""
import sqlite3

_default_db = None


def get_connection():
    """Open the file only when the application needs it."""
    global _default_db
    if _default_db is None:
        _default_db = sqlite3.connect("expenses.db")
        _default_db.execute(CREATE_TABLE)
    return _default_db


def close_connection():
    global _default_db
    if _default_db is not None:
        _default_db.close()
        _default_db = None


CREATE_TABLE = """
    CREATE TABLE IF NOT EXISTS expenses (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        category TEXT NOT NULL,
        amount INTEGER NOT NULL,
        date TEXT
    )
"""


def create_table(db=None):
    if db is None:
        db = get_connection()
    db.execute(CREATE_TABLE)


def insert_expense(category, amount, date=None, db=None):
    if db is None:
        db = get_connection()
    with db:
        db.execute(
            "INSERT INTO expenses (category, amount, date) VALUES (?, ?, ?)",
            (category, amount, date),
        )


def get_expenses(db=None):
    if db is None:
        db = get_connection()
    rows = db.execute("SELECT id, category, amount, date FROM expenses ORDER BY id")
    return [
        {"id": expense_id, "category": category, "amount": amount, "date": date}
        for expense_id, category, amount, date in rows
    ]


def _target(expense_id, expected):
    """Match the displayed values in the same statement that changes the row."""
    if expected is None:
        return "id = ?", (expense_id,)
    # IS also matches two NULL dates.
    return "id = ? AND category = ? AND amount = ? AND date IS ?", (
        expense_id, expected["category"], expected["amount"], expected["date"]
    )


def delete_expense(expense_id, db=None, *, expected=None):
    if db is None:
        db = get_connection()
    condition, params = _target(expense_id, expected)
    with db:
        cursor = db.execute("DELETE FROM expenses WHERE " + condition, params)
    return cursor.rowcount == 1


def edit_expense(expense_id, category, amount, date=None, db=None, *, expected=None):
    if db is None:
        db = get_connection()
    condition, params = _target(expense_id, expected)
    with db:
        cursor = db.execute(
            "UPDATE expenses SET category = ?, amount = ?, date = ? WHERE " + condition,
            (category, amount, date, *params),
        )
    return cursor.rowcount == 1
