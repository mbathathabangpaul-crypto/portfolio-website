
import sqlite3
from pathlib import Path

# Locate the database
database_path = Path("backend/database.db")

if not database_path.exists():
    print("ERROR: Database file not found!")
    raise SystemExit(1)

connection = sqlite3.connect(database_path)
cursor = connection.cursor()

print("\n===== EXISTING DATABASE TABLES =====")

cursor.execute("""
    SELECT name
    FROM sqlite_master
    WHERE type = 'table'
    ORDER BY name
""")

for table in cursor.fetchall():
    print(table[0])

print("\n===== EXISTING INDEXES =====")

cursor.execute("""
    SELECT name, tbl_name
    FROM sqlite_master
    WHERE type = 'index'
    AND sql IS NOT NULL
    ORDER BY name
""")

for index in cursor.fetchall():
    print(f"Index: {index[0]} | Table: {index[1]}")

connection.close()

print("\n===== DATABASE INSPECTION COMPLETE =====")
