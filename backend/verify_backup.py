
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

DATABASES = {
    "Main database": BASE_DIR / "database.db",
    "Backup database": BASE_DIR / "database_backup.db"
}

def get_database_summary(database_path):
    connection = sqlite3.connect(database_path)

    try:
        events = connection.execute("""
            SELECT event_type, visitor_id, page_path, project_name
            FROM analytics_events
            ORDER BY id
        """).fetchall()

        stats = connection.execute("""
            SELECT *
            FROM portfolio_stats
            ORDER BY id
        """).fetchall()

        return events, stats

    finally:
        connection.close()


main_events, main_stats = get_database_summary(
    DATABASES["Main database"]
)

backup_events, backup_stats = get_database_summary(
    DATABASES["Backup database"]
)

print("Main database events:", len(main_events))
print("Backup database events:", len(backup_events))

print("\nEvents match:", main_events == backup_events)
print("Statistics match:", main_stats == backup_stats)

if main_events == backup_events and main_stats == backup_stats:
    print("\nSUCCESS: Backup contents match the main database.")
else:
    print("\nWARNING: Database contents differ.")
