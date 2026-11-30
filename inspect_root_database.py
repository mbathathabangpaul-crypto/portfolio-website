import sqlite3
from pathlib import Path

databases = {
    "ROOT DATABASE": Path("database.db"),
    "BACKEND DATABASE": Path("backend/database.db"),
}

for label, path in databases.items():

    print("\n" + "=" * 55)
    print(label)
    print("PATH:", path)

    if not path.exists():
        print("NOT FOUND")
        continue

    connection = sqlite3.connect(
        f"file:{path.resolve().as_posix()}?mode=ro",
        uri=True
    )

    try:
        print(
            "INTEGRITY:",
            connection.execute("PRAGMA integrity_check").fetchone()[0]
        )

        tables = connection.execute("""
            SELECT name
            FROM sqlite_master
            WHERE type = 'table'
            AND name NOT LIKE 'sqlite_%'
            ORDER BY name
        """).fetchall()

        for (table,) in tables:
            count = connection.execute(
                f'SELECT COUNT(*) FROM "{table}"'
            ).fetchone()[0]

            print(f"{table}: {count} records")

    finally:
        connection.close()

print("\nDATABASE INSPECTION COMPLETE")
