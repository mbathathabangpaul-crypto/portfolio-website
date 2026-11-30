import sqlite3

databases = {
    "LIVE DATABASE": "backend/database.db",
    "DEPLOYMENT BACKUP": "backups/database-before-deployment-20261127-185335.db"
}

for label, path in databases.items():
    print(f"\n===== {label} =====")
    print("FILE:", path)

    connection = sqlite3.connect(path)

    print("INTEGRITY:",
          connection.execute("PRAGMA integrity_check").fetchone()[0])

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

    indexes = connection.execute("""
        SELECT name
        FROM sqlite_master
        WHERE type = 'index'
        AND sql IS NOT NULL
        ORDER BY name
    """).fetchall()

    print("INDEXES:", [index[0] for index in indexes])

    connection.close()
