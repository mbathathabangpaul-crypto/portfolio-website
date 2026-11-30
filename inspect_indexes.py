import sqlite3

connection = sqlite3.connect("backend/database.db")

indexes = connection.execute("""
    SELECT name, sql
    FROM sqlite_master
    WHERE type = 'index'
      AND tbl_name = 'analytics_events'
""").fetchall()

print("Existing analytics_events indexes:")

for index in indexes:
    print(index)

connection.close()
