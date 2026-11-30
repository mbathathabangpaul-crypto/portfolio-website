import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATABASE = BASE_DIR / "database.db"

connection = sqlite3.connect(DATABASE)

try:
    connection.execute("BEGIN")

    connection.execute("""
        CREATE TABLE IF NOT EXISTS analytics_visitors (
            visitor_id TEXT PRIMARY KEY,
            first_seen TEXT NOT NULL,
            last_seen TEXT NOT NULL,
            total_visits INTEGER NOT NULL DEFAULT 1
                CHECK (total_visits >= 1)
        )
    """)

    connection.execute("""
        INSERT OR IGNORE INTO analytics_visitors (
            visitor_id,
            first_seen,
            last_seen,
            total_visits
        )
        SELECT
            visitor_id,
            MIN(created_at),
            MAX(created_at),
            COUNT(*)
        FROM analytics_events
        WHERE event_type = 'page_view'
          AND visitor_id IS NOT NULL
          AND TRIM(visitor_id) != ''
        GROUP BY visitor_id
    """)

    connection.commit()

    print("Visitor migration completed successfully.")

    visitors = connection.execute("""
        SELECT visitor_id, first_seen, last_seen, total_visits
        FROM analytics_visitors
        ORDER BY first_seen
    """).fetchall()

    print(f"\nExisting visitors migrated: {len(visitors)}")

    for visitor in visitors:
        print(visitor)

except sqlite3.Error:
    connection.rollback()
    raise

finally:
    connection.close()
