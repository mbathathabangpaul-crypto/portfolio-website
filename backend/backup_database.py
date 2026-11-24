
"""
Create a complete SQLite backup of the portfolio database.
"""

import sqlite3
from pathlib import Path
import os

BASE_DIR = Path(__file__).resolve().parent

SOURCE_DATABASE = BASE_DIR / "database.db"
BACKUP_DATABASE = BASE_DIR / "database_backup.db"
TEMP_DATABASE = BASE_DIR / "database_backup.tmp.db"


def backup_database():
    if not SOURCE_DATABASE.exists():
        raise FileNotFoundError(
            f"Source database not found: {SOURCE_DATABASE}"
        )

    source = sqlite3.connect(SOURCE_DATABASE)
    destination = None

    try:
        destination = sqlite3.connect(TEMP_DATABASE)

        # Copy the complete database, including tables,
        # records, indexes and database structure.
        source.backup(destination)

        destination.commit()

        # Verify the new backup.
        integrity = destination.execute(
            "PRAGMA integrity_check"
        ).fetchone()[0]

        if integrity != "ok":
            raise sqlite3.DatabaseError(
                f"Backup integrity check failed: {integrity}"
            )

        tables = {
            row[0]
            for row in destination.execute(
                """
                SELECT name
                FROM sqlite_master
                WHERE type = 'table'
                """
            ).fetchall()
        }

        required_tables = {
            "portfolio_stats",
            "analytics_events"
        }

        if not required_tables.issubset(tables):
            raise sqlite3.DatabaseError(
                "Backup is missing required tables."
            )

        print("Database backup verified successfully.")
        print("Portfolio records:",
              destination.execute(
                  "SELECT COUNT(*) FROM portfolio_stats"
              ).fetchone()[0])

        print("Analytics records:",
              destination.execute(
                  "SELECT COUNT(*) FROM analytics_events"
              ).fetchone()[0])

    finally:
        if destination is not None:
            destination.close()

        source.close()

    # Replace the previous backup only after verification.
    os.replace(TEMP_DATABASE, BACKUP_DATABASE)

    print(f"Backup saved to: {BACKUP_DATABASE}")


if __name__ == "__main__":
    backup_database()
