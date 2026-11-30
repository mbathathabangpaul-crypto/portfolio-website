import sqlite3
from pathlib import Path

paths = {
    "MAIN": Path("backend/database.db"),
    "BACKUP": Path("backend/database_backup.db"),
    "RESTORE_TEST": Path("backend/restore_test.db")
}

databases = {}

for label, path in paths.items():
    uri = path.resolve().as_uri() + "?mode=ro"
    databases[label] = sqlite3.connect(uri, uri=True)

def inspect(label, db):
    available = {
        row[0] for row in db.execute(
            "SELECT name FROM sqlite_master WHERE type='table'"
        )
    }

    print("\n" + "=" * 60)
    print(label)

    if "portfolio_stats" in available:
        print("PORTFOLIO STATS:")
        print(db.execute(
            "SELECT * FROM portfolio_stats"
        ).fetchall())

    if "analytics_events" in available:
        print("EVENT COUNTS:")
        print(db.execute("""
            SELECT event_type, COUNT(*)
            FROM analytics_events
            GROUP BY event_type
        """).fetchall())

        print("EVENT DATE RANGE:")
        print(db.execute("""
            SELECT MIN(created_at), MAX(created_at)
            FROM analytics_events
        """).fetchone())

        print("EVENT RECORDS:")
        print(db.execute("""
            SELECT id, event_type, page_path,
                   project_name, created_at
            FROM analytics_events
            ORDER BY id
        """).fetchall())

    if "analytics_visitors" in available:
        print("VISITOR SUMMARY:")
        print(db.execute("""
            SELECT COUNT(*), MIN(first_seen), MAX(last_seen),
                   SUM(total_visits)
            FROM analytics_visitors
        """).fetchone())
    else:
        print("VISITOR TABLE: MISSING")

for label, db in databases.items():
    inspect(label, db)

print("\n" + "=" * 60)
print("BACKUP EVENT COMPARISON")

main_ids = {
    row[0] for row in databases["MAIN"].execute(
        "SELECT id FROM analytics_events"
    )
}

for label in ("BACKUP", "RESTORE_TEST"):
    backup_ids = {
        row[0] for row in databases[label].execute(
            "SELECT id FROM analytics_events"
        )
    }

    print("\n", label)
    print("Records also in main:", len(main_ids & backup_ids))
    print("Records missing from main:", sorted(backup_ids - main_ids))
    print("Records absent from backup:", sorted(main_ids - backup_ids))

for db in databases.values():
    db.close()
