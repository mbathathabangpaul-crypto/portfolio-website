
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

BACKUP_DB = BASE_DIR / "database_backup.db"
RESTORE_DB = BASE_DIR / "restore_test.db"

# Remove an old temporary test database, if present.
if RESTORE_DB.exists():
    RESTORE_DB.unlink()

# Restore the backup into a separate database.
source = sqlite3.connect(BACKUP_DB)
destination = sqlite3.connect(RESTORE_DB)

try:
    source.backup(destination)
    print("Backup restored successfully.")

finally:
    destination.close()
    source.close()

# Verify the restored database.
connection = sqlite3.connect(RESTORE_DB)

try:
    integrity = connection.execute(
        "PRAGMA integrity_check"
    ).fetchone()[0]

    events = connection.execute(
        "SELECT COUNT(*) FROM analytics_events"
    ).fetchone()[0]

    stats = connection.execute(
        "SELECT * FROM portfolio_stats"
    ).fetchall()

    print("Restored database integrity:", integrity)
    print("Restored events:", events)
    print("Restored portfolio statistics:", stats)

finally:
    connection.close()
