import sqlite3

connection = sqlite3.connect('expenses.db')

def create_table(db=connection):
    db.execute('''CREATE TABLE IF NOT EXISTS expenses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    category TEXT NOT NULL,
    amount INTEGER NOT NULL,
    date TEXT 
)''')

create_table()

def insert_expense(category, amount, date=None,db =connection):
    insert_query = "INSERT INTO expenses (category, amount, date) VALUES (?, ?, ?)"
    db.execute(insert_query, (category, amount, date))
    db.commit()

def get_expenses(db=connection):
    select_query = "SELECT id, category, amount, date FROM expenses"
    cursor = db.execute(select_query)
    expenses = [{"id": row[0],"category": row[1], "amount": row[2], "date": row[3]} for row in cursor.fetchall()]
    return expenses


def delete_expense(expense_id, db=connection):
    delete_query = "DELETE FROM expenses WHERE id = ?"
    db.execute(delete_query, (expense_id,))
    db.commit()

def edit_expense(expense_id, category, amount, date=None, db=connection):
    edit_query = "UPDATE expenses SET category = ?, amount = ?, date = ? WHERE id = ?"
    db.execute(edit_query, (category, amount, date, expense_id))
    db.commit()
