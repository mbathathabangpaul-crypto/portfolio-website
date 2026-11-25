import sqlite3

connection = sqlite3.connect("backend/database.db")

print("===== DATABASE TABLES =====")

tables = connection.execute(
    "SELECT name FROM sqlite_master WHERE type='table'"
).fetchall()

for table in tables:
    print(table[0])

print("\n===== DATABASE INDEXES =====")

indexes = connection.execute(
    "SELECT name, tbl_name FROM sqlite_master WHERE type='index'"
).fetchall()

for index in indexes:
    print(index)

connection.close()
