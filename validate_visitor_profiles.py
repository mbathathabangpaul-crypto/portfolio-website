import sqlite3

connection = sqlite3.connect("backend/database.db")

print("VISITOR PROFILE VS EVENT VALIDATION:")

query = """
SELECT
    v.visitor_id,
    v.total_visits AS recorded_total_visits,
    COUNT(e.id) AS actual_page_views,
    CASE
        WHEN v.total_visits = COUNT(e.id) THEN 'MATCH'
        ELSE 'MISMATCH'
    END AS validation
FROM analytics_visitors v
LEFT JOIN analytics_events e
    ON v.visitor_id = e.visitor_id
    AND e.event_type = 'page_view'
GROUP BY v.visitor_id, v.total_visits
ORDER BY v.visitor_id
"""

for row in connection.execute(query).fetchall():
    print(row)

connection.close()
