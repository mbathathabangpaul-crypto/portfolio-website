# Database Backup and Recovery

## 1. Overview

The Portfolio Analytics Platform uses SQLite to store application and analytics data.

Database backups help protect information against accidental deletion, corruption, or unexpected application failures.

## 2. Backup Objectives

The backup system is designed to:

- Protect stored analytics data.
- Maintain historical records.
- Support database recovery.
- Reduce the risk of permanent data loss.

## 3. Database Backup Process

The application includes database backup functionality.

The backup process should:

1. Identify the active SQLite database.
2. Create a consistent database backup.
3. Store the backup in the designated backup directory.
4. Preserve the original database.
5. Allow the backup to be restored when required.

## 4. Backup Storage

Database backup files should be stored separately from the active database.

Recommended structure:

```text
Newone/
│
├── backups/
│   ├── portfolio_backup.db
│   └── ...
│
├── backend/
├── tests/
├── docs/
└── ...
```

The actual backup location depends on the application's configuration.

## 5. Database Restoration

To restore a database:

1. Stop the application.
2. Identify the required backup file.
3. Preserve a copy of the current database before replacing it.
4. Restore the selected backup using the application's recovery procedure.
5. Restart the application.
6. Verify that the database and dashboard are functioning correctly.

**Important:** Never overwrite the active database without preserving a copy first.

## 6. Backup Testing

The backup functionality should be tested regularly.

Recommended checks include:

- Confirming that backup files are created.
- Verifying that backup files are valid SQLite databases.
- Confirming that database records can be recovered.
- Running automated backup tests.

Run the backup tests using:

```powershell
python -m pytest tests/test_database_backup.py -v
```

## 7. Best Practices

- Create backups before major database changes.
- Keep backup files separate from the active database.
- Test restoration procedures.
- Avoid manually editing backup files.
- Maintain multiple backup copies where possible.
- Protect backup files from unauthorized access.

## 8. Recovery Considerations

A successful recovery should preserve:

- Portfolio analytics records.
- Page view information.
- Project activity.
- CV download statistics.
- Other stored application records.

## 9. Conclusion

Database backup and recovery are important components of the Portfolio Analytics Platform.

They help maintain data integrity, improve reliability, and support business continuity.

---

**Project:** Portfolio Analytics Platform  
**Document:** Database Backup and Recovery  
**Database:** SQLite
