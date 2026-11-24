import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

DATABASE = BASE_DIR / "database.db"

connection = sqlite3.connect(DATABASE)

try:
    print("CREATING COMPOSITE INDEX")

    connection.execute("""
        CREATE INDEX IF NOT EXISTS idx_event_visitor
        ON analytics_events(event_type, visitor_id)
    """)

    connection.commit()

    print("Index created successfully.")

    print("\nVERIFYING INDEX")

    indexes = connection.execute("""
        PRAGMA index_list(analytics_events)
    """).fetchall()

    for index in indexes:
        print(index)

    print("\nVERIFYING QUERY PLAN")

    plan = connection.execute("""
        EXPLAIN QUERY PLAN
        SELECT 1
        FROM analytics_events
        WHERE event_type = ?
        AND visitor_id = ?
        LIMIT 1
    """, ("page_view", "test-visitor-001")).fetchall()

    for item in plan:
        print(item)

finally:
    connection.close()