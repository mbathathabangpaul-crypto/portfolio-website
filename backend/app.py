
# This section contains the Flask API.

from pathlib import Path
import sqlite3
from datetime import datetime, timezone, timedelta

from flask import Flask, jsonify, request


app = Flask(__name__)

# Always locate the database relative to this Python file.
BASE_DIR = Path(__file__).resolve().parent
DATABASE = BASE_DIR / "database.db"

ALLOWED_ORIGINS = {
    "http://127.0.0.1:5500",
    "http://localhost:5500",
    "http://127.0.0.1:5000",
    "http://localhost:5000",
    "https://mbathathabangpaul-crypto.github.io",
}


def get_connection():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection


@app.after_request
def add_cors_headers(response):
    origin = request.headers.get("Origin")

    if origin in ALLOWED_ORIGINS:
        response.headers["Access-Control-Allow-Origin"] = origin
        response.headers["Vary"] = "Origin"
        response.headers["Access-Control-Allow-Methods"] = "GET, POST, OPTIONS"
        response.headers["Access-Control-Allow-Headers"] = "Content-Type"

    return response


@app.route("/api/stats", methods=["GET"])
def stats():
    try:
        connection = get_connection()

        try:
            row = connection.execute("""
                SELECT
                    total_visitors,
                    cv_downloads,
                    project_views
                FROM portfolio_stats
                WHERE id = 1
            """).fetchone()

            if row is None:
                return jsonify({
                    "error": "Statistics record not found"
                }), 404

            return jsonify({
                "total_visitors": row["total_visitors"],
                "cv_downloads": row["cv_downloads"],
                "project_views": row["project_views"]
            })

        finally:
            connection.close()

    except sqlite3.Error:
        app.logger.exception(
            "Unable to retrieve portfolio statistics"
        )

        return jsonify({
            "error": "Unable to retrieve portfolio statistics"
        }), 500


@app.route("/api/events", methods=["POST", "OPTIONS"])
def record_event():
    if request.method == "OPTIONS":
        return "", 204

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "Invalid JSON data"}), 400

    event_type = data.get("event_type")
    visitor_id = data.get("visitor_id")
    page_path = data.get("page_path")
    project_name = data.get("project_name")

    allowed_events = {
        "page_view",
        "cv_download",
        "project_view"
    }

    if event_type not in allowed_events:
        return jsonify({"error": "Invalid event type"}), 400

    if not isinstance(visitor_id, str) or not visitor_id.strip():
        return jsonify({"error": "A visitor ID is required"}), 400

    if event_type == "project_view" and (
        not isinstance(project_name, str) or not project_name.strip()
    ):
        return jsonify({"error": "A project name is required"}), 400

    # Initialise connection as None so connection failures
    # can also be handled by the exception handler.
    connection = None

    try:
        connection = get_connection()

        cursor = connection.cursor()

        # Count each visitor only once, but retain every page-view event.
        new_visitor = False

        if event_type == "page_view":
            existing = cursor.execute("""
                SELECT 1
                FROM analytics_events
                WHERE event_type = 'page_view'
                AND visitor_id = ?
                LIMIT 1
            """, (visitor_id,)).fetchone()

            new_visitor = existing is None

        cursor.execute("""
            INSERT INTO analytics_events (
                event_type,
                visitor_id,
                page_path,
                project_name
            )
            VALUES (?, ?, ?, ?)
        """, (event_type, visitor_id, page_path, project_name))

        if new_visitor:
            cursor.execute("""
                UPDATE portfolio_stats
                SET total_visitors = total_visitors + 1
                WHERE id = 1
            """)

        elif event_type == "cv_download":
            cursor.execute("""
                UPDATE portfolio_stats
                SET cv_downloads = cv_downloads + 1
                WHERE id = 1
            """)

        elif event_type == "project_view":
            cursor.execute("""
                UPDATE portfolio_stats
                SET project_views = project_views + 1
                WHERE id = 1
            """)

        connection.commit()

        return jsonify({
            "message": "Analytics event recorded successfully",
            "event_type": event_type
        }), 201

    except sqlite3.Error:
        if connection is not None:
            connection.rollback()

        app.logger.exception("Unable to record analytics event")

        return jsonify({
            "error": "Database operation failed"
        }), 500

    finally:
        if connection is not None:
            connection.close()


@app.route("/api/recent-events", methods=["GET"])
def recent_events():
    try:
        limit = int(request.args.get("limit", 20))
        limit = max(1, min(limit, 50))

    except (ValueError, TypeError):
        return jsonify({"error": "Invalid limit"}), 400

    try:
        connection = get_connection()

        try:
            rows = connection.execute("""
                SELECT
                    event_type,
                    page_path,
                    project_name,
                    created_at
                FROM analytics_events
                ORDER BY created_at DESC, rowid DESC
                LIMIT ?
            """, (limit,)).fetchall()

            events = [
                {
                    "event_type": row["event_type"],
                    "page_path": row["page_path"],
                    "project_name": row["project_name"],
                    "created_at": row["created_at"]
                }
                for row in rows
            ]

            return jsonify({"events": events})

        finally:
            connection.close()

    except sqlite3.Error:
        app.logger.exception("Unable to retrieve recent events")

        return jsonify({
            "error": "Unable to retrieve recent events"
        }), 500


@app.route("/api/analytics", methods=["GET"])
def analytics():
    # Number of days to retrieve (7, 30 or 90).
    try:
        days = int(request.args.get("days", 7))

    except (ValueError, TypeError):
        return jsonify({"error": "Invalid days parameter"}), 400

    if days not in (7, 30, 90):
        return jsonify({"error": "Days must be 7, 30 or 90"}), 400

    try:
        connection = get_connection()

        try:
            cursor = connection.cursor()

            # Retrieve daily activity from the existing database.
            rows = cursor.execute("""
                SELECT
                    date(created_at) AS activity_date,

                    COUNT(
                        CASE WHEN event_type = 'page_view'
                        THEN 1 END
                    ) AS page_views,

                    COUNT(
                        DISTINCT CASE WHEN event_type = 'page_view'
                        THEN visitor_id END
                    ) AS unique_visitors,

                    COUNT(
                        CASE WHEN event_type = 'project_view'
                        THEN 1 END
                    ) AS project_views,

                    COUNT(
                        CASE WHEN event_type = 'cv_download'
                        THEN 1 END
                    ) AS cv_downloads

                FROM analytics_events

                WHERE date(created_at) >= date('now', ?)
                  AND date(created_at) <= date('now')

                GROUP BY date(created_at)
                ORDER BY activity_date ASC

            """, (f"-{days - 1} days",)).fetchall()

            # Include dates with zero activity.
            activity = {
                row["activity_date"]: {
                    "page_views": row["page_views"],
                    "unique_visitors": row["unique_visitors"],
                    "project_views": row["project_views"],
                    "cv_downloads": row["cv_downloads"]
                }
                for row in rows
            }

            today = datetime.now(timezone.utc).date()
            daily_data = []

            for offset in range(days - 1, -1, -1):
                current_date = today - timedelta(days=offset)
                date_key = current_date.isoformat()

                daily_data.append({
                    "date": date_key,

                    "page_views": activity.get(
                        date_key, {}
                    ).get("page_views", 0),

                    "unique_visitors": activity.get(
                        date_key, {}
                    ).get("unique_visitors", 0),

                    "project_views": activity.get(
                        date_key, {}
                    ).get("project_views", 0),

                    "cv_downloads": activity.get(
                        date_key, {}
                    ).get("cv_downloads", 0)
                })

            return jsonify({
                "period_days": days,
                "daily_activity": daily_data
            })

        finally:
            connection.close()

    except sqlite3.Error:
        app.logger.exception("Unable to retrieve analytics")

        return jsonify({
            "error": "Unable to retrieve analytics data"
        }), 500


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )

# This section contains the Flask API.

from pathlib import Path
import sqlite3
from datetime import datetime, timezone, timedelta

from flask import Flask, jsonify, request


app = Flask(__name__)

# Always locate the database relative to this Python file.
BASE_DIR = Path(__file__).resolve().parent
DATABASE = BASE_DIR / "database.db"

ALLOWED_ORIGINS = {
    "http://127.0.0.1:5500",
    "http://localhost:5500",
    "http://127.0.0.1:5000",
    "http://localhost:5000",
    "https://mbathathabangpaul-crypto.github.io",
}


def get_connection():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection


@app.after_request
def add_cors_headers(response):
    origin = request.headers.get("Origin")

    if origin in ALLOWED_ORIGINS:
        response.headers["Access-Control-Allow-Origin"] = origin
        response.headers["Vary"] = "Origin"
        response.headers["Access-Control-Allow-Methods"] = "GET, POST, OPTIONS"
        response.headers["Access-Control-Allow-Headers"] = "Content-Type"

    return response


@app.route("/api/stats", methods=["GET"])
def stats():
    try:
        connection = get_connection()

        try:
            row = connection.execute("""
                SELECT
                    total_visitors,
                    cv_downloads,
                    project_views
                FROM portfolio_stats
                WHERE id = 1
            """).fetchone()

            if row is None:
                return jsonify({
                    "error": "Statistics record not found"
                }), 404

            return jsonify({
                "total_visitors": row["total_visitors"],
                "cv_downloads": row["cv_downloads"],
                "project_views": row["project_views"]
            })

        finally:
            connection.close()

    except sqlite3.Error:
        app.logger.exception(
            "Unable to retrieve portfolio statistics"
        )

        return jsonify({
            "error": "Unable to retrieve portfolio statistics"
        }), 500


@app.route("/api/events", methods=["POST", "OPTIONS"])
def record_event():
    if request.method == "OPTIONS":
        return "", 204

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "Invalid JSON data"}), 400

    event_type = data.get("event_type")
    visitor_id = data.get("visitor_id")
    page_path = data.get("page_path")
    project_name = data.get("project_name")

    allowed_events = {
        "page_view",
        "cv_download",
        "project_view"
    }

    if event_type not in allowed_events:
        return jsonify({"error": "Invalid event type"}), 400

    if not isinstance(visitor_id, str) or not visitor_id.strip():
        return jsonify({"error": "A visitor ID is required"}), 400

    if event_type == "project_view" and (
        not isinstance(project_name, str) or not project_name.strip()
    ):
        return jsonify({"error": "A project name is required"}), 400

    # Initialise connection as None so connection failures
    # can also be handled by the exception handler.
    connection = None

    try:
        connection = get_connection()

        cursor = connection.cursor()

        # Count each visitor only once, but retain every page-view event.
        new_visitor = False

        if event_type == "page_view":
            existing = cursor.execute("""
                SELECT 1
                FROM analytics_events
                WHERE event_type = 'page_view'
                AND visitor_id = ?
                LIMIT 1
            """, (visitor_id,)).fetchone()

            new_visitor = existing is None

        cursor.execute("""
            INSERT INTO analytics_events (
                event_type,
                visitor_id,
                page_path,
                project_name
            )
            VALUES (?, ?, ?, ?)
        """, (event_type, visitor_id, page_path, project_name))

        if new_visitor:
            cursor.execute("""
                UPDATE portfolio_stats
                SET total_visitors = total_visitors + 1
                WHERE id = 1
            """)

        elif event_type == "cv_download":
            cursor.execute("""
                UPDATE portfolio_stats
                SET cv_downloads = cv_downloads + 1
                WHERE id = 1
            """)

        elif event_type == "project_view":
            cursor.execute("""
                UPDATE portfolio_stats
                SET project_views = project_views + 1
                WHERE id = 1
            """)

        connection.commit()

        return jsonify({
            "message": "Analytics event recorded successfully",
            "event_type": event_type
        }), 201

    except sqlite3.Error:
        if connection is not None:
            connection.rollback()

        app.logger.exception("Unable to record analytics event")

        return jsonify({
            "error": "Database operation failed"
        }), 500

    finally:
        if connection is not None:
            connection.close()


@app.route("/api/recent-events", methods=["GET"])
def recent_events():
    try:
        limit = int(request.args.get("limit", 20))
        limit = max(1, min(limit, 50))

    except (ValueError, TypeError):
        return jsonify({"error": "Invalid limit"}), 400

    try:
        connection = get_connection()

        try:
            rows = connection.execute("""
                SELECT
                    event_type,
                    page_path,
                    project_name,
                    created_at
                FROM analytics_events
                ORDER BY created_at DESC, rowid DESC
                LIMIT ?
            """, (limit,)).fetchall()

            events = [
                {
                    "event_type": row["event_type"],
                    "page_path": row["page_path"],
                    "project_name": row["project_name"],
                    "created_at": row["created_at"]
                }
                for row in rows
            ]

            return jsonify({"events": events})

        finally:
            connection.close()

    except sqlite3.Error:
        app.logger.exception("Unable to retrieve recent events")

        return jsonify({
            "error": "Unable to retrieve recent events"
        }), 500


@app.route("/api/analytics", methods=["GET"])
def analytics():
    # Number of days to retrieve (7, 30 or 90).
    try:
        days = int(request.args.get("days", 7))

    except (ValueError, TypeError):
        return jsonify({"error": "Invalid days parameter"}), 400

    if days not in (7, 30, 90):
        return jsonify({"error": "Days must be 7, 30 or 90"}), 400

    try:
        connection = get_connection()

        try:
            cursor = connection.cursor()

            # Retrieve daily activity from the existing database.
            rows = cursor.execute("""
                SELECT
                    date(created_at) AS activity_date,

                    COUNT(
                        CASE WHEN event_type = 'page_view'
                        THEN 1 END
                    ) AS page_views,

                    COUNT(
                        DISTINCT CASE WHEN event_type = 'page_view'
                        THEN visitor_id END
                    ) AS unique_visitors,

                    COUNT(
                        CASE WHEN event_type = 'project_view'
                        THEN 1 END
                    ) AS project_views,

                    COUNT(
                        CASE WHEN event_type = 'cv_download'
                        THEN 1 END
                    ) AS cv_downloads

                FROM analytics_events

                WHERE date(created_at) >= date('now', ?)
                  AND date(created_at) <= date('now')

                GROUP BY date(created_at)
                ORDER BY activity_date ASC

            """, (f"-{days - 1} days",)).fetchall()

            # Include dates with zero activity.
            activity = {
                row["activity_date"]: {
                    "page_views": row["page_views"],
                    "unique_visitors": row["unique_visitors"],
                    "project_views": row["project_views"],
                    "cv_downloads": row["cv_downloads"]
                }
                for row in rows
            }

            today = datetime.now(timezone.utc).date()
            daily_data = []

            for offset in range(days - 1, -1, -1):
                current_date = today - timedelta(days=offset)
                date_key = current_date.isoformat()

                daily_data.append({
                    "date": date_key,

                    "page_views": activity.get(
                        date_key, {}
                    ).get("page_views", 0),

                    "unique_visitors": activity.get(
                        date_key, {}
                    ).get("unique_visitors", 0),

                    "project_views": activity.get(
                        date_key, {}
                    ).get("project_views", 0),

                    "cv_downloads": activity.get(
                        date_key, {}
                    ).get("cv_downloads", 0)
                })

            return jsonify({
                "period_days": days,
                "daily_activity": daily_data
            })

        finally:
            connection.close()

    except sqlite3.Error:
        app.logger.exception("Unable to retrieve analytics")

        return jsonify({
            "error": "Unable to retrieve analytics data"
        }), 500


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )
