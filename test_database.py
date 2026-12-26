import sqlite3
import database

connection = sqlite3.connect(":memory:")

database.create_table(connection)

expenses = database.get_expenses(connection)

assert expenses == []