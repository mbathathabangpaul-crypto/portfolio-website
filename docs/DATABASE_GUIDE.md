# Database Management Guide

## 1. Introduction

This guide explains how to initialize, access, maintain, back up and restore the SQLite database used by the portfolio application.

The database supports visitor tracking, portfolio statistics, CV download monitoring and project engagement analytics.

**Database engine:** SQLite

**Main database:** `backend/database.db`

**Backup database:** `backend/database_backup.db`

## 2. Database Structure

The application uses two primary database tables:

| Table              | Purpose                                    |
| ------------------ | ------------------------------------------ |
| `portfolio_stats`  | Stores aggregated portfolio statistics     |
| `analytics_events` | Stores individual visitor activity records |

For detailed column definitions and constraints, refer to [DATABASE_SCHEMA.md](DATABASE_SCHEMA.md).

## 3. Database Initialization

The database initialization script is:

`backend/init_db.py`

To initialize the database, execute the following command from the project root:

```bash
python backend/init_db.py
```

The initialization process:

1. Creates the required database tables if they do not exist.
2. Inserts the initial portfolio statistics record.
3. Creates indexes for analytics queries.
4. Commits the database changes.

The initialization script uses `CREATE TABLE IF NOT EXISTS`, helping preserve existing database tables.

## 4. Database Connection

The Flask application connects to SQLite through the `get_connection()` function in:

`backend/app.py`

The connection uses SQLite's row factory:

```python
def get_connection():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection
```

Using `sqlite3.Row` allows database records to be accessed using column names as well as positional indexes.

Database connections should be closed after operations to release resources.

## 5. Viewing Database Information

The project includes a database inspection script:

`backend/check_database.py`

Run it using:

```bash
python backend/check_database.py
```

This script can be used to inspect the database structure and available records according to its implementation.

## 6. Creating a Database Backup

The project includes an automated backup script:

`backend/backup_database.py`

Execute:

```bash
python backend/backup_database.py
```

The backup process:

1. Checks that the source database exists.
2. Creates a temporary backup database.
3. Copies the complete SQLite database using SQLite's backup API.
4. Runs an integrity check.
5. Verifies that the required tables exist.
6. Replaces the previous backup only after successful verification.

The resulting backup is saved as:

`backend/database_backup.db`

The previous backup is not replaced if the new backup fails its verification checks.

## 7. Verifying Database Integrity

The project includes:

`backend/verify_backup.py`

Run:

```bash
python backend/verify_backup.py
```

The verification script checks:

- SQLite database integrity.
- Required database tables.
- Total analytics event records.
- Whether the main database and backup contain matching event records.
- Whether portfolio statistics match.

A successful comparison should report:

```text
Events match: True
Statistics match: True
```

## 8. Testing Database Restoration

The project includes:

`backend/test_database_restore.py`

Run:

```bash
python backend/test_database_restore.py
```

This script restores the backup into a separate temporary database named:

`backend/restore_test.db`

It then checks the restored database's integrity and retrieves its analytics records and portfolio statistics.

**Important:** The restoration test uses a separate database and does not overwrite the original database or backup.

After completing the test, remove the temporary database:

```powershell
Remove-Item .\backend\restore_test.db
```

Only run this command after confirming that the restoration test has completed.

## 9. Database Maintenance Recommendations

To maintain database reliability:

- Create backups regularly.
- Verify backups after creation.
- Keep backup files separate from the primary database where practical.
- Test restoration procedures periodically.
- Avoid manually editing production database records.
- Monitor database size as visitor activity increases.
- Keep database credentials and sensitive configuration out of source control.

## 10. Troubleshooting

### Database file not found

Confirm that the database exists at:

`backend/database.db`

Initialize the database if it has not yet been created.

### Database is locked

Check whether another process is accessing the database. Close unnecessary database connections and retry the operation.

### Backup verification fails

Check the source database integrity before creating another backup.

### Restoration fails

Confirm that the backup file exists and passes SQLite's integrity check before attempting restoration again.

## 11. Related Documentation

- [DATABASE_SCHEMA.md](DATABASE_SCHEMA.md) – Database tables, columns and indexes.
- [DATABASE_BACKUP.md](DATABASE_BACKUP.md) – Backup and recovery procedures.
- [API_DOCUMENTATION.md](API_DOCUMENTATION.md) – Flask API endpoints.
- [TESTING_GUIDE.md](TESTING_GUIDE.md) – Automated testing procedures.
- [TROUBLESHOOTING.md](TROUBLESHOOTING.md) – Common application issues.

## 12. Summary

The portfolio application uses SQLite to manage visitor activity and aggregated portfolio statistics.

Its database management functionality includes initialization, database inspection, automated backup creation, integrity verification and restoration testing.

These processes help maintain database reliability and support the continued operation of the portfolio analytics system.
