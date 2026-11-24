
from pathlib import Path
import sqlite3

BASE_DIR = Path(__file__).resolve().parent
DATABASE = BASE_DIR / "database.db"

conn = sqlite3.connect(DATABASE)
conn.row_factory = sqlite3.Row

print("\n========== PORTFOLIO STATISTICS ==========")

stats = conn.execute("""
    SELECT *
    FROM portfolio_stats
""").fetchall()

for row in stats:
    for key in row.keys():
        print(f"{key}: {row[key]}")

print("\n========== ANALYTICS EVENTS ==========")

events = conn.execute("""
    SELECT *
    FROM analytics_events
    ORDER BY id DESC
""").fetchall()

for event in events:
    print(dict(event))

conn.close()

print("\n========== INSPECTION COMPLETE ==========")
