import sqlite3
from pathlib import Path
from datetime import datetime

BASE_DIR = Path(__file__).resolve().parent.parent

DATABASE = BASE_DIR / "backend" / "database.db"
BACKUP_DIR = BASE_DIR / "backups"

BACKUP_DIR.mkdir(exist_ok=True)

timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

BACKUP_FILE = BACKUP_DIR / f"database_backup_{timestamp}.db"

source = sqlite3.connect(DATABASE)
destination = sqlite3.connect(BACKUP_FILE)

try:
    source.backup(destination)

    result = destination.execute(
        "PRAGMA integrity_check"
    ).fetchone()

    print("Backup created:", BACKUP_FILE)
    print("Integrity check:", result[0])

finally:
    destination.close()
    source.close()