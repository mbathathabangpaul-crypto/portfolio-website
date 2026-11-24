
import sys
import sqlite3
from pathlib import Path

import pytest

# Add project root to Python's import path
PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

import backend.app as portfolio_app


@pytest.fixture
def client(tmp_path, monkeypatch):
    """Create an isolated test database for every test."""

    db_path = tmp_path / "test.db"

    connection = sqlite3.connect(db_path)
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE portfolio_stats (
            id INTEGER PRIMARY KEY,
            total_visitors INTEGER DEFAULT 0,
            cv_downloads INTEGER DEFAULT 0,
            project_views INTEGER DEFAULT 0
        )
    """)

    cursor.execute("""
        CREATE TABLE analytics_events (
            event_type TEXT NOT NULL,
            visitor_id TEXT NOT NULL,
            page_path TEXT,
            project_name TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    cursor.execute("""
        INSERT INTO portfolio_stats (
            id,
            total_visitors,
            cv_downloads,
            project_views
        )
        VALUES (1, 0, 0, 0)
    """)

    connection.commit()
    connection.close()

    monkeypatch.setattr(portfolio_app, "DATABASE", db_path)

    portfolio_app.app.config["TESTING"] = True

    with portfolio_app.app.test_client() as test_client:
        yield test_client


def test_get_stats(client):
    response = client.get("/api/stats")

    assert response.status_code == 200

    data = response.get_json()

    assert data["total_visitors"] == 0
    assert data["cv_downloads"] == 0
    assert data["project_views"] == 0


def test_record_page_view(client):
    response = client.post(
        "/api/events",
        json={
            "event_type": "page_view",
            "visitor_id": "visitor-1",
            "page_path": "/"
        }
    )

    assert response.status_code == 201

    stats = client.get("/api/stats").get_json()

    assert stats["total_visitors"] == 1


def test_duplicate_page_view_not_counted_twice(client):
    payload = {
        "event_type": "page_view",
        "visitor_id": "visitor-1",
        "page_path": "/"
    }

    client.post("/api/events", json=payload)
    client.post("/api/events", json=payload)

    stats = client.get("/api/stats").get_json()

    assert stats["total_visitors"] == 1


def test_cv_download_increments_counter(client):
    response = client.post(
        "/api/events",
        json={
            "event_type": "cv_download",
            "visitor_id": "visitor-1"
        }
    )

    assert response.status_code == 201

    stats = client.get("/api/stats").get_json()

    assert stats["cv_downloads"] == 1


def test_project_view_increments_counter(client):
    response = client.post(
        "/api/events",
        json={
            "event_type": "project_view",
            "visitor_id": "visitor-1",
            "project_name": "Portfolio Website"
        }
    )

    assert response.status_code == 201

    stats = client.get("/api/stats").get_json()

    assert stats["project_views"] == 1


def test_invalid_event_type(client):
    response = client.post(
        "/api/events",
        json={
            "event_type": "invalid",
            "visitor_id": "visitor-1"
        }
    )

    assert response.status_code == 400
    assert response.get_json()["error"] == "Invalid event type"


def test_missing_visitor_id(client):
    response = client.post(
        "/api/events",
        json={
            "event_type": "page_view"
        }
    )

    assert response.status_code == 400

    assert response.get_json()["error"] == "A visitor ID is required"


def test_project_view_requires_project_name(client):
    response = client.post(
        "/api/events",
        json={
            "event_type": "project_view",
            "visitor_id": "visitor-1"
        }
    )

    assert response.status_code == 400

    assert response.get_json()["error"] == "A project name is required"


def test_recent_events(client):
    client.post(
        "/api/events",
        json={
            "event_type": "page_view",
            "visitor_id": "visitor-1",
            "page_path": "/"
        }
    )

    response = client.get("/api/recent-events")

    assert response.status_code == 200

    data = response.get_json()

    assert "events" in data
    assert len(data["events"]) == 1
    assert data["events"][0]["event_type"] == "page_view"


def test_invalid_recent_events_limit(client):
    response = client.get("/api/recent-events?limit=abc")

    assert response.status_code == 400

    assert response.get_json()["error"] == "Invalid limit"


def test_analytics_default_period(client):
    response = client.get("/api/analytics")

    assert response.status_code == 200

    data = response.get_json()

    assert data["period_days"] == 7
    assert len(data["daily_activity"]) == 7


def test_invalid_analytics_days(client):
    response = client.get("/api/analytics?days=15")

    assert response.status_code == 400

    assert response.get_json()["error"] == "Days must be 7, 30 or 90"


def test_options_request(client):
    response = client.options("/api/events")

    assert response.status_code == 204


def test_get_stats_handles_database_error(client, monkeypatch):
    def failing_connection():
        raise sqlite3.OperationalError("Database unavailable")

    monkeypatch.setattr(
        portfolio_app,
        "get_connection",
        failing_connection
    )

    response = client.get("/api/stats")

    assert response.status_code == 500


def test_events_reject_json_list(client):
    response = client.post(
        "/api/events",
        json=["page_view", "visitor-1"]
    )

    assert response.status_code == 400

    assert response.get_json()["error"] == "Invalid JSON data"
    
    
def test_empty_visitor_id_is_rejected(client):
    response = client.post(
        "/api/events",
        json={
            "event_type": "page_view",
            "visitor_id": "   "
        }
    )

    assert response.status_code == 400

    assert response.get_json()["error"] == "A visitor ID is required"


def test_record_event_handles_database_connection_error(client, monkeypatch):
    def failing_connection():
        raise sqlite3.OperationalError("Database unavailable")

    monkeypatch.setattr(
        portfolio_app,
        "get_connection",
        failing_connection
    )

    response = client.post(
        "/api/events",
        json={
            "event_type": "page_view",
            "visitor_id": "visitor-1"
        }
    )

    assert response.status_code == 500

    assert response.get_json()["error"] == "Database operation failed"
