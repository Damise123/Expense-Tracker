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
    expenses = [{"category": row[0], "amount": row[1], "date": row[2]} for row in cursor.fetchall()]
    return expenses




