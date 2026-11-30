import sqlite3

live = "backend/database.db"
backup = "backups/database-before-deployment-20261127-185335.db"

tables = [
    "analytics_events",
    "analytics_visitors",
    "portfolio_stats"
]

def read_database(path):
    connection = sqlite3.connect(path)
    results = {}

    for table in tables:
        results[table] = connection.execute(
            f'SELECT * FROM "{table}" ORDER BY 1'
        ).fetchall()

    connection.close()
    return results

live_data = read_database(live)
backup_data = read_database(backup)

print("\n===== RECORD-BY-RECORD COMPARISON =====")

for table in tables:
    identical = live_data[table] == backup_data[table]

    print(f"\n{table}")
    print("Live records:", len(live_data[table]))
    print("Backup records:", len(backup_data[table]))
    print("Identical:", identical)

    if not identical:
        print("LIVE:", live_data[table])
        print("BACKUP:", backup_data[table])

print("\n===== COMPARISON COMPLETE =====")
