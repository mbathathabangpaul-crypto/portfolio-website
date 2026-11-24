import sqlite3
from pathlib import Path
from datetime import datetime

project_dir = Path.cwd()
source_path = project_dir / "backend" / "database.db"
backup_dir = project_dir / "backups"

backup_dir.mkdir(exist_ok=True)

timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
backup_path = backup_dir / f"database_before_visitor_registry_{timestamp}.db"

if not source_path.exists():
    raise FileNotFoundError(f"Database not found: {source_path}")

source = sqlite3.connect(source_path)
destination = sqlite3.connect(backup_path)

try:
    source.backup(destination)
    integrity = destination.execute(
        "PRAGMA integrity_check"
    ).fetchone()[0]

    event_count = destination.execute(
        "SELECT COUNT(*) FROM analytics_events"
    ).fetchone()[0]

    stats = destination.execute(
        "SELECT total_visitors, cv_downloads, project_views "
        "FROM portfolio_stats WHERE id = 1"
    ).fetchone()

    print("Backup:", backup_path)
    print("Integrity:", integrity)
    print("Analytics events:", event_count)
    print("Portfolio statistics:", stats)

    if integrity != "ok":
        raise RuntimeError("Backup integrity check failed.")

finally:
    destination.close()
    source.close()
