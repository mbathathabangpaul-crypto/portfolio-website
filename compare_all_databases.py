import sqlite3
from pathlib import Path

databases = {
    "MAIN": Path("backend/database.db"),
    "PRESERVED": Path("backups/database-preserved-20261127-192322.db"),
    "BACKUP": Path("backend/database_backup.db"),
    "RESTORE_TEST": Path("backend/restore_test.db"),
}

for name, path in databases.items():
    print("\n" + "=" * 65)
    print(f"DATABASE: {name}")
    print(f"PATH: {path}")

    if not path.exists():
        print("STATUS: FILE NOT FOUND")
        continue

    connection = sqlite3.connect(
        f"file:{path.resolve().as_posix()}?mode=ro",
        uri=True
    )

    try:
        integrity = connection.execute(
            "PRAGMA integrity_check"
        ).fetchone()[0]

        print("INTEGRITY:", integrity)

        tables = connection.execute("""
            SELECT name
            FROM sqlite_master
            WHERE type = 'table'
            AND name NOT LIKE 'sqlite_%'
            ORDER BY name
        """).fetchall()

        print("\nTABLES AND RECORD COUNTS:")

        for (table,) in tables:
            count = connection.execute(
                f'SELECT COUNT(*) FROM "{table}"'
            ).fetchone()[0]

            print(f"{table}: {count}")

    except sqlite3.Error as error:
        print("ERROR:", error)

    finally:
        connection.close()

print("\n" + "=" * 65)
print("READ-ONLY DATABASE COMPARISON COMPLETE")
