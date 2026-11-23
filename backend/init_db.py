
import sqlite3

connection = sqlite3.connect("backend/database.db")

cursor = connection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS portfolio_stats (
    id INTEGER PRIMARY KEY,
    total_visitors INTEGER DEFAULT 0,
    cv_downloads INTEGER DEFAULT 0,
    project_views INTEGER DEFAULT 0
)
""")

cursor.execute("""
INSERT OR IGNORE INTO portfolio_stats (
    id,
    total_visitors,
    cv_downloads,
    project_views
)
VALUES (1, 0, 0, 0)
""")

connection.commit()
connection.close()

print("Portfolio database initialized successfully.")
