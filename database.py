import sqlite3

connection = sqlite3.connect('expenses.db')

connection.execute('''CREATE TABLE IF NOT EXISTS expenses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    category TEXT NOT NULL,
    amount INTEGER NOT NULL,
    date TEXT 
)''')

def insert_expense(category, amount, date=None):
    insert_query = "INSERT INTO expenses (category, amount, date) VALUES (?, ?, ?)"
    connection.execute(insert_query, (category, amount, date))
    connection.commit()

def get_expenses():
    select_query = "SELECT id, category, amount, date FROM expenses"
    cursor = connection.execute(select_query)
    expenses = [{"id": row[0],"category": row[1], "amount": row[2], "date": row[3]} for row in cursor.fetchall()]
    return expenses


def delete_expense(expense_id):
    delete_query = "DELETE FROM expenses WHERE id = ?"
    connection.execute(delete_query, (expense_id,))
    connection.commit()

def edit_expense(expense_id, category, amount, date=None):
    edit_query = "UPDATE expenses SET category = ?, amount = ?, date = ? WHERE id = ?"
    connection.execute(edit_query, (category, amount, date, expense_id))
    connection.commit()
