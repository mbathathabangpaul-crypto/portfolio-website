import sqlite3

connection = sqlite3.connect("backend/database.db")

for table in ["analytics_visitors", "analytics_events"]:
    print(f"\n--- {table} ---")

    result = connection.execute(
        "SELECT sql FROM sqlite_master WHERE type='table' AND name=?",
        (table,)
    ).fetchone()

    print(result[0] if result else "TABLE NOT FOUND")

connection.close()
