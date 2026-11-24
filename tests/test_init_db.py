
import sqlite3
import pytest

from backend import init_db


@pytest.fixture
def database(tmp_path, monkeypatch):
    """Create an isolated database for testing."""

    test_database = tmp_path / "test_database.db"

    monkeypatch.setattr(
        init_db,
        "DATABASE",
        str(test_database)
    )

    return test_database


def test_initialize_database_creates_tables(database):
    """Check that database tables are created."""

    init_db.initialize_database()

    connection = sqlite3.connect(database)
    cursor = connection.cursor()

    cursor.execute("""
        SELECT name
        FROM sqlite_master
        WHERE type = 'table'
    """)

    tables = [row[0] for row in cursor.fetchall()]

    assert "portfolio_stats" in tables
    assert "analytics_events" in tables

    connection.close()


def test_initialize_database_creates_initial_stats(database):
    """Check that the initial statistics record is created."""

    init_db.initialize_database()

    connection = sqlite3.connect(database)

    cursor = connection.execute("""
        SELECT
            id,
            total_visitors,
            cv_downloads,
            project_views
        FROM portfolio_stats
    """)

    stats = cursor.fetchone()

    assert stats == (1, 0, 0, 0)

    connection.close()


def test_initialize_database_creates_indexes(database):
    """Check that analytics indexes are created."""

    init_db.initialize_database()

    connection = sqlite3.connect(database)

    cursor = connection.execute("""
        SELECT name
        FROM sqlite_master
        WHERE type = 'index'
    """)

    indexes = [row[0] for row in cursor.fetchall()]

    assert "idx_event_type" in indexes
    assert "idx_event_date" in indexes

    connection.close()


def test_initialize_database_is_idempotent(database):
    """Check that running initialization twice preserves statistics."""

    init_db.initialize_database()

    connection = sqlite3.connect(database)

    connection.execute("""
        UPDATE portfolio_stats
        SET
            total_visitors = 25,
            cv_downloads = 10,
            project_views = 8
        WHERE id = 1
    """)

    connection.commit()
    connection.close()

    # Initialise the database again
    init_db.initialize_database()

    connection = sqlite3.connect(database)

    stats = connection.execute("""
        SELECT
            total_visitors,
            cv_downloads,
            project_views
        FROM portfolio_stats
        WHERE id = 1
    """).fetchone()

    assert stats == (25, 10, 8)

    connection.close()


def test_analytics_events_reject_invalid_event_type(database):
    """Check that invalid event types are rejected."""

    init_db.initialize_database()

    connection = sqlite3.connect(database)

    with pytest.raises(sqlite3.IntegrityError):
        connection.execute("""
            INSERT INTO analytics_events (
                event_type,
                visitor_id
            )
            VALUES (?, ?)
        """, ("invalid_event", "visitor-1"))

    connection.close()


def test_analytics_events_accept_valid_event_types(database):
    """Check that all supported event types are accepted."""

    init_db.initialize_database()

    connection = sqlite3.connect(database)

    valid_events = [
        ("page_view", "visitor-1"),
        ("cv_download", "visitor-2"),
        ("project_view", "visitor-3")
    ]

    connection.executemany("""
        INSERT INTO analytics_events (
            event_type,
            visitor_id
        )
        VALUES (?, ?)
    """, valid_events)

    connection.commit()

    count = connection.execute("""
        SELECT COUNT(*)
        FROM analytics_events
    """).fetchone()[0]

    assert count == 3

    connection.close()
