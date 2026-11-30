import sqlite3

connection = sqlite3.connect("backend/database.db")

for table in ["analytics_events", "analytics_visitors"]:
    print(f"\n===== INDEXES: {table} =====")

    indexes = connection.execute(
        "PRAGMA index_list(" + table + ")"
    ).fetchall()

    for index in indexes:
        print(index)

connection.close()
