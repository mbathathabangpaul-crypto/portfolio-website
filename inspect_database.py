import sqlite3

database = "backups/database-before-deployment-20261127-185335.db"

connection = sqlite3.connect(database)

print("\n===== DATABASE TABLES AND STRUCTURES =====")

tables = connection.execute("""
    SELECT name, sql
    FROM sqlite_master
    WHERE type = 'table'
    ORDER BY name
""").fetchall()

for name, sql in tables:
    print(f"\nTABLE: {name}")
    print(sql)

    columns = connection.execute(
        f'PRAGMA table_info("{name}")'
    ).fetchall()

    for column in columns:
        print("COLUMN:", column)

print("\n===== INDEXES =====")

indexes = connection.execute("""
    SELECT name, tbl_name, sql
    FROM sqlite_master
    WHERE type = 'index'
    ORDER BY tbl_name, name
""").fetchall()

for index in indexes:
    print(index)

print("\n===== FOREIGN KEY CHECK =====")

print(connection.execute(
    "PRAGMA foreign_key_check"
).fetchall())

connection.close()
