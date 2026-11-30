import sqlite3
from pathlib import Path
from datetime import datetime

source_path = Path("backend/database.db")
backup_folder = Path("backups")
backup_folder.mkdir(exist_ok=True)

timestamp = datetime.now().strftime("%Y%m%d-%H%M%S")
backup_path = backup_folder / f"database-preserved-{timestamp}.db"

source = sqlite3.connect(source_path)
destination = sqlite3.connect(backup_path)

try:
    source.backup(destination)

    integrity = destination.execute(
        "PRAGMA integrity_check"
    ).fetchone()[0]

    print("BACKUP:", backup_path)
    print("INTEGRITY:", integrity)

    for table in (
        "analytics_events",
        "analytics_visitors",
        "portfolio_stats"
    ):
        count = destination.execute(
            f'SELECT COUNT(*) FROM "{table}"'
        ).fetchone()[0]

        print(f"{table}: {count} records")

finally:
    destination.close()
    source.close()
