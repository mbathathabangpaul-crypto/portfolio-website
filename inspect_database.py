import sqlite3

database = "backend/database.db"

connection = sqlite3.connect(database)

print("DATABASE TABLES")

tables = connection.execute(
    "SELECT name FROM sqlite_master WHERE type='table' ORDER BY name"
).fetchall()

for table in tables:
    table_name = table[0]

    print(f"\nTABLE: {table_name}")

    columns = connection.execute(
        f"PRAGMA table_info({table_name})"
    ).fetchall()

    for column in columns:
        print(column)

connection.close()
