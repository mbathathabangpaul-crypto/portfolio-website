
#Database initialisation
import os
from pathlib import Path
import sqlite3

# Use the Render persistent disk when DATABASE_PATH is configured.
# Otherwise, use the local database during development.
BASE_DIR = Path(__file__).resolve().parent
DATABASE = Path(
    os.getenv("DATABASE_PATH", str(BASE_DIR / "database.db"))
)


def initialize_database():
    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()

    try:
        # Existing summary table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS portfolio_stats (
                id INTEGER PRIMARY KEY,
                total_visitors INTEGER DEFAULT 0,
                cv_downloads INTEGER DEFAULT 0,
                project_views INTEGER DEFAULT 0
            )
        """)

        # Ensure the initial statistics record exists
        cursor.execute("""
            INSERT OR IGNORE INTO portfolio_stats (
                id,
                total_visitors,
                cv_downloads,
                project_views
            )
            VALUES (1, 0, 0, 0)
        """)

        # New table for individual analytics events
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS analytics_events (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                event_type TEXT NOT NULL
                    CHECK (
                        event_type IN (
                            'page_view',
                            'cv_download',
                            'project_view'
                        )
                    ),
                visitor_id TEXT,
                page_path TEXT,
                project_name TEXT,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
        """)

        # Track unique visitors and returning visits
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS analytics_visitors (
                visitor_id TEXT PRIMARY KEY,
                first_seen TEXT NOT NULL,
                last_seen TEXT NOT NULL,
                total_visits INTEGER NOT NULL DEFAULT 1
                    CHECK (total_visits >= 1)
            )
        """)

        # Improve query performance
        cursor.execute("""
            CREATE INDEX IF NOT EXISTS idx_event_type
            ON analytics_events(event_type)
        """)

        cursor.execute("""
            CREATE INDEX IF NOT EXISTS idx_event_date
            ON analytics_events(created_at)
        """)

        connection.commit()

        print("Portfolio database initialized successfully.")
        print("Analytics events table is ready.")

    except sqlite3.Error:
        connection.rollback()
        raise

    finally:
        connection.close()


if __name__ == "__main__":
    initialize_database()
