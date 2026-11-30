import sqlite3

connection = sqlite3.connect("backend/database.db")

print("===== PORTFOLIO STATISTICS =====")

stats = connection.execute("""
    SELECT * FROM portfolio_stats
""").fetchall()

for row in stats:
    print(row)

print("\n===== ACTUAL UNIQUE VISITORS =====")

actual = connection.execute("""
    SELECT COUNT(DISTINCT visitor_id)
    FROM analytics_events
    WHERE event_type = 'page_view'
      AND visitor_id IS NOT NULL
      AND TRIM(visitor_id) != ''
""").fetchone()[0]

print("Actual unique visitors:", actual)

print("\n===== STORED VISITOR PROFILES =====")

profiles = connection.execute("""
    SELECT COUNT(*) FROM analytics_visitors
""").fetchone()[0]

print("Stored visitor profiles:", profiles)

connection.close()
