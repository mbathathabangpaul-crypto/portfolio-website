# Database Schema Documentation

## 1. Overview

The portfolio application uses SQLite as its relational database management system.

The database stores portfolio statistics and individual visitor activity events. It supports the portfolio analytics dashboard, visitor tracking, CV download tracking and project engagement monitoring.

**Database location:** `backend/database.db`

**Database engine:** SQLite

**Database initialization:** `backend/init_db.py`

## 2. Database Tables

The database contains two primary tables:

- `portfolio_stats`
- `analytics_events`

### 2.1 portfolio_stats

The `portfolio_stats` table stores aggregated portfolio statistics.

| Column         | Data Type | Constraints | Description                         |
| -------------- | --------- | ----------- | ----------------------------------- |
| id             | INTEGER   | PRIMARY KEY | Unique statistics record identifier |
| total_visitors | INTEGER   | DEFAULT 0   | Total number of unique visitors     |
| cv_downloads   | INTEGER   | DEFAULT 0   | Number of CV downloads              |
| project_views  | INTEGER   | DEFAULT 0   | Number of project views             |

**Purpose:**

This table maintains summary statistics used by the portfolio dashboard and the `/api/stats` endpoint.

The application initializes a default statistics record with `id = 1`.

### 2.2 analytics_events

The `analytics_events` table stores individual visitor interactions.

| Column       | Data Type | Constraints               | Description                          |
| ------------ | --------- | ------------------------- | ------------------------------------ |
| id           | INTEGER   | PRIMARY KEY AUTOINCREMENT | Unique event identifier              |
| event_type   | TEXT      | NOT NULL, CHECK           | Type of visitor activity             |
| visitor_id   | TEXT      | None                      | Identifier associated with a visitor |
| page_path    | TEXT      | None                      | Page where the event occurred        |
| project_name | TEXT      | None                      | Name of the viewed project           |
| created_at   | TEXT      | DEFAULT CURRENT_TIMESTAMP | Date and time the event was recorded |

**Supported event types:**

- `page_view` – records a portfolio page visit.
- `cv_download` – records a CV download.
- `project_view` – records a project interaction.

The `CHECK` constraint ensures that only supported event types are stored.

## 3. Database Indexes

The application creates two indexes on the `analytics_events` table to improve query performance.

| Index          | Column     | Purpose                               |
| -------------- | ---------- | ------------------------------------- |
| idx_event_type | event_type | Improves filtering by event type      |
| idx_event_date | created_at | Improves date-based analytics queries |

These indexes support queries used by the analytics dashboard and reporting endpoints.

## 4. Database Relationships

The database uses two separate tables for storing event-level information and aggregated statistics.

- `analytics_events` stores individual visitor interactions.
- `portfolio_stats` stores summary counters.

There are currently no declared foreign key relationships between these tables.

The Flask application manages updates to the summary statistics when relevant events are recorded.

## 5. Data Integrity and Constraints

The database uses several SQLite features to maintain data integrity:

- Primary keys uniquely identify database records.
- `AUTOINCREMENT` generates unique event identifiers.
- `NOT NULL` ensures every analytics event has an event type.
- `CHECK` restricts event types to supported values.
- `DEFAULT` provides initial values for statistics and timestamps.
- Database transactions use `COMMIT` and `ROLLBACK` to manage successful and failed operations.

## 6. Database Initialization

The database is initialized using:

`backend/init_db.py`

Run the following command from the project root directory:

```bash
python backend/init_db.py
```

The initialization script:

1. Creates the `portfolio_stats` table if it does not exist.
2. Inserts the initial statistics record if required.
3. Creates the `analytics_events` table if it does not exist.
4. Creates the analytics indexes.
5. Commits successful database changes.

Existing tables are preserved through the use of `CREATE TABLE IF NOT EXISTS`.

## 7. Database Backup

The project includes a database backup script:

`backend/backup_database.py`

It also includes backup verification and restoration testing scripts:

- `backend/verify_backup.py`
- `backend/test_database_restore.py`

See [DATABASE_BACKUP.md](DATABASE_BACKUP.md) for backup procedures, integrity checks and restoration instructions.

## 8. Database Location and Configuration

The SQLite database is stored locally in the backend directory.

The database initialization script currently references:

`backend/database.db`

The Flask application uses the database connection configuration defined in `backend/app.py`.

Ensure that database paths are correct when running the application from different working directories.

## 9. Summary

The SQLite database provides the foundation for portfolio analytics and visitor activity tracking.

Its structure separates aggregated statistics from individual event records, making it possible to monitor portfolio engagement, generate analytics reports and maintain historical visitor activity.

The database is supported by initialization, backup, integrity verification and restoration scripts.
