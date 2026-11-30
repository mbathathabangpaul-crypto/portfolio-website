import sqlite3
from pathlib import Path
from collections import Counter

main_path = Path("backend/database.db")
preserved_path = Path(
    "backups/database-preserved-20261127-192322.db"
)

def inspect(path):
    connection = sqlite3.connect(
        f"file:{path.resolve().as_posix()}?mode=ro",
        uri=True
    )

    tables = connection.execute("""
        SELECT name, sql
        FROM sqlite_master
        WHERE type = 'table'
        AND name NOT LIKE 'sqlite_%'
        ORDER BY name
    """).fetchall()

    result = {}

    for table, schema in tables:
        rows = connection.execute(
            f'SELECT * FROM "{table}"'
        ).fetchall()

        result[table] = {
            "schema": schema,
            "rows": Counter(repr(row) for row in rows)
        }

    connection.close()
    return result

main = inspect(main_path)
preserved = inspect(preserved_path)

print("\n===== EXACT DATABASE COMPARISON =====")

print("MAIN TABLES:", sorted(main))
print("PRESERVED TABLES:", sorted(preserved))

if set(main) != set(preserved):
    print("RESULT: TABLE STRUCTURES DIFFER")

else:
    for table in sorted(main):
        schema_match = (
            main[table]["schema"] == preserved[table]["schema"]
        )

        data_match = (
            main[table]["rows"] == preserved[table]["rows"]
        )

        print(f"\nTABLE: {table}")
        print("SCHEMA MATCH:", schema_match)
        print("DATA MATCH:", data_match)

print("\n===== VERIFICATION COMPLETE =====")
