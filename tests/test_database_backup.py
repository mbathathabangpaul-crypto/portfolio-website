
import sqlite3
from pathlib import Path

import pytest


PROJECT_ROOT = Path(__file__).resolve().parents[1]
BACKUP_DATABASE = PROJECT_ROOT / "backend" / "database_backup.db"


def test_backup_database_exists():
    assert BACKUP_DATABASE.exists()


def test_backup_database_integrity():
    connection = sqlite3.connect(BACKUP_DATABASE)

    try:
        result = connection.execute(
            "PRAGMA integrity_check"
        ).fetchone()

        assert result[0] == "ok"
    finally:
        connection.close()


def test_backup_contains_portfolio_stats():
    connection = sqlite3.connect(BACKUP_DATABASE)

    try:
        tables = connection.execute(
            "SELECT name FROM sqlite_master WHERE type='table'"
        ).fetchall()

        table_names = [table[0] for table in tables]

        assert "portfolio_stats" in table_names
    finally:
        connection.close()


def test_backup_contains_analytics_events():
    connection = sqlite3.connect(BACKUP_DATABASE)

    try:
        tables = connection.execute(
            "SELECT name FROM sqlite_master WHERE type='table'"
        ).fetchall()

        table_names = [table[0] for table in tables]

        assert "analytics_events" in table_names
    finally:
        connection.close()


def test_backup_has_statistics_record():
    connection = sqlite3.connect(BACKUP_DATABASE)

    try:
        result = connection.execute(
            "SELECT COUNT(*) FROM portfolio_stats"
        ).fetchone()

        assert result[0] == 1
    finally:
        connection.close()


def test_backup_statistics_are_non_negative():
    connection = sqlite3.connect(BACKUP_DATABASE)

    try:
        result = connection.execute(
            """
            SELECT total_visitors, cv_downloads, project_views
            FROM portfolio_stats
            """
        ).fetchone()

        assert result is not None
        assert all(value >= 0 for value in result)
    finally:
        connection.close()
