import sqlite3

connection = sqlite3.connect("backend/database.db")

print("VISITOR PROFILES:")
profiles = connection.execute("""
    SELECT visitor_id, first_seen, last_seen, total_visits
    FROM analytics_visitors
    ORDER BY visitor_id
""").fetchall()

for profile in profiles:
    print(profile)

print("\nHISTORICAL PAGE VIEW COUNTS:")
events = connection.execute("""
    SELECT visitor_id, MIN(created_at), MAX(created_at), COUNT(*)
    FROM analytics_events
    WHERE event_type = 'page_view'
      AND visitor_id IS NOT NULL
      AND TRIM(visitor_id) != ''
    GROUP BY visitor_id
    ORDER BY visitor_id
""").fetchall()

for event in events:
    print(event)

print("\nTOTAL DISTINCT PAGE VIEW VISITORS:")
print(connection.execute("""
    SELECT COUNT(DISTINCT visitor_id)
    FROM analytics_events
    WHERE event_type = 'page_view'
      AND visitor_id IS NOT NULL
      AND TRIM(visitor_id) != ''
""").fetchone()[0])

connection.close()
