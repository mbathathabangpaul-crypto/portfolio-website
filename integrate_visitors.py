from pathlib import Path
import shutil
from datetime import datetime

app_file = Path("backend/app.py")

source = app_file.read_text(encoding="utf-8")

old = '''        # Count each visitor only once, but retain every page-view event.
        new_visitor = False

        if event_type == "page_view":
            existing = cursor.execute("""
                SELECT 1
                FROM analytics_events
                WHERE event_type = 'page_view'
                AND visitor_id = ?
                LIMIT 1
            """, (visitor_id,)).fetchone()

            new_visitor = existing is None

        cursor.execute("""
            INSERT INTO analytics_events (
                event_type,
                visitor_id,
                page_path,
                project_name
            )
            VALUES (?, ?, ?, ?)
        """, (event_type, visitor_id, page_path, project_name))

        if new_visitor:
            cursor.execute("""
                UPDATE portfolio_stats
                SET total_visitors = total_visitors + 1
                WHERE id = 1
            """)

'''

new = '''        # Check whether this visitor has been recorded before.
        new_visitor = False

        if event_type == "page_view":
            existing = cursor.execute("""
                SELECT 1
                FROM analytics_visitors
                WHERE visitor_id = ?
                LIMIT 1
            """, (visitor_id,)).fetchone()

            new_visitor = existing is None

        # Preserve every analytics event.
        cursor.execute("""
            INSERT INTO analytics_events (
                event_type,
                visitor_id,
                page_path,
                project_name
            )
            VALUES (?, ?, ?, ?)
        """, (event_type, visitor_id, page_path, project_name))

        # Maintain dedicated visitor records.
        if event_type == "page_view":
            cursor.execute("""
                INSERT INTO analytics_visitors (
                    visitor_id,
                    first_seen,
                    last_seen,
                    total_visits
                )
                VALUES (?, CURRENT_TIMESTAMP, CURRENT_TIMESTAMP, 1)
                ON CONFLICT(visitor_id)
                DO UPDATE SET
                    last_seen = CURRENT_TIMESTAMP,
                    total_visits = analytics_visitors.total_visits + 1
            """, (visitor_id,))

        if new_visitor:
            cursor.execute("""
                UPDATE portfolio_stats
                SET total_visitors = total_visitors + 1
                WHERE id = 1
            """)

'''

if old not in source:
    raise SystemExit(
        "STOP: Expected code was not found. No changes made."
    )

backup = app_file.with_name(
    f"app.py.before_visitor_integration_{datetime.now():%Y%m%d_%H%M%S}.bak"
)

shutil.copy2(app_file, backup)

app_file.write_text(
    source.replace(old, new, 1),
    encoding="utf-8"
)

print("Visitor tracking integration completed.")
print(f"Backup created: {backup}")
