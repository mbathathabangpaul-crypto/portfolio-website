from pathlib import Path
from datetime import datetime
import shutil

file = Path("backend/init_db.py")
source = file.read_text(encoding="utf-8")

anchor = '''        # Improve query performance
'''

addition = '''        # Track unique visitors and returning visits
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
'''

if source.count(anchor) != 1:
    raise SystemExit("STOP: Expected insertion point not found. No changes made.")

backup = file.with_name(
    f"init_db_before_visitors_{datetime.now():%Y%m%d_%H%M%S}.bak"
)

shutil.copy2(file, backup)

file.write_text(
    source.replace(anchor, addition, 1),
    encoding="utf-8"
)

print("Database initialisation updated successfully.")
print(f"Backup created: {backup}")
