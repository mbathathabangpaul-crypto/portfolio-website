import sqlite3

connection = sqlite3.connect("backend/database.db")

tables = connection.execute("""
    SELECT name, sql
    FROM sqlite_master
    WHERE type = 'table'
      AND name LIKE 'analytics_%'
    ORDER BY name
""").fetchall()

print("ANALYTICS TABLES:")

for name, definition in tables:
    print(f"\nTable: {name}")
    print(definition)

connection.close()
