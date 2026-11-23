
from flask import Flask, jsonify
import sqlite3

app = Flask(__name__)

DATABASE = "backend/database.db"


@app.route("/api/stats", methods=["GET"])
def stats():

    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    try:
        cursor.execute("""
            SELECT
                total_visitors,
                cv_downloads,
                project_views
            FROM portfolio_stats
            WHERE id = 1
        """)

        row = cursor.fetchone()

        return jsonify({
            "total_visitors": row[0],
            "cv_downloads": row[1],
            "project_views": row[2]
        })

    finally:
        conn.close()


if __name__ == "__main__":
    app.run(debug=True)
