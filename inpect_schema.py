import sqlite3
from pathlib import Path

database = Path(__file__).resolve().parent / "database.db"

connection = sqlite3.connect(database)

print("\n===== SQLITE VERSION =====")
print(sqlite3.sqlite_version)

print("\n===== JOURNAL MODE =====")
print(connection.execute(
    "PRAGMA journal_mode"
).fetchone()[0])

print("\n===== BUSY TIMEOUT =====")
print(connection.execute(
    "PRAGMA busy_timeout"
).fetchone()[0])

print("\n===== FOREIGN KEY SETTING =====")
print(connection.execute(
    "PRAGMA foreign_keys"
).fetchone()[0])

connection.close()