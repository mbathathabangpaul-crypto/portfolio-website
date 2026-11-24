
import sqlite3
import pytest
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATABASE = PROJECT_ROOT / "backend" / "database.db"


def test_main_database_exists():
    assert DATABASE.exists()


def test_main_database_integrity():
    connection = sqlite3.connect(
        f"{DATABASE.as_uri()}?mode=ro",
        uri=True
    )

    result = connection.execute(
        "PRAGMA integrity_check"
    ).fetchone()[0]

    connection.close()

    assert result == "ok"


def test_main_database_has_required_tables():
    connection = sqlite3.connect(
        f"{DATABASE.as_uri()}?mode=ro",
        uri=True
    )

    tables = {
        row[0]
        for row in connection.execute("""
            SELECT name
            FROM sqlite_master
            WHERE type = 'table'
        """).fetchall()
    }

    connection.close()

    assert "portfolio_stats" in tables
    assert "analytics_events" in tables


def test_portfolio_stats_has_one_record():
    connection = sqlite3.connect(
        f"{DATABASE.as_uri()}?mode=ro",
        uri=True
    )

    count = connection.execute(
        "SELECT COUNT(*) FROM portfolio_stats"
    ).fetchone()[0]

    connection.close()

    assert count == 1


def test_analytics_events_table_is_readable():
    connection = sqlite3.connect(
        f"{DATABASE.as_uri()}?mode=ro",
        uri=True
    )

    count = connection.execute(
        "SELECT COUNT(*) FROM analytics_events"
    ).fetchone()[0]

    connection.close()

    assert count >= 0


def test_portfolio_statistics_are_non_negative():
    connection = sqlite3.connect(
        f"{DATABASE.as_uri()}?mode=ro",
        uri=True
    )

    stats = connection.execute("""
        SELECT
            total_visitors,
            cv_downloads,
            project_views
        FROM portfolio_stats
        WHERE id = 1
    """).fetchone()

    connection.close()

    assert stats is not None
    assert all(value >= 0 for value in stats)
