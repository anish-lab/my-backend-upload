# py-backend/app.py
import os
from pathlib import Path
from dotenv import load_dotenv
from flask import Flask, jsonify, request
from flask_cors import CORS
import psycopg2
from psycopg2.extras import RealDictCursor

# load .env
BASE_DIR = Path(__file__).parent
load_dotenv(BASE_DIR / ".env")

DATABASE_URL = os.getenv("DATABASE_URL")
if not DATABASE_URL:
    raise RuntimeError("DATABASE_URL not set in .env")

app = Flask(__name__)
CORS(app)

def get_conn():
    return psycopg2.connect(DATABASE_URL, cursor_factory=RealDictCursor)

@app.route("/api/classmates", methods=["GET"])
def get_all_classmates():
    try:
        with get_conn() as conn:
            with conn.cursor() as cur:
                cur.execute("SELECT id, name, gender, attendance FROM classmates ORDER BY id;")
                rows = cur.fetchall()
                return jsonify(rows)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/api/classmates", methods=["POST"])
def create_classmate():
    payload = request.get_json() or {}
    name = payload.get("name")
    gender = payload.get("gender")
    attendance = payload.get("attendance")

    if not name:
        return jsonify({"error":"name is required"}), 400
    if attendance is None:
        attendance = 0

    try:
        with get_conn() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    "INSERT INTO classmates (name, gender, attendance) VALUES (%s,%s,%s) RETURNING id, name, gender, attendance",
                    (name, gender, attendance)
                )
                row = cur.fetchone()
                conn.commit()
                return jsonify(row), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/api/classmates/<int:c_id>", methods=["PUT"])
def update_classmate(c_id):
    payload = request.get_json() or {}
    name = payload.get("name")
    gender = payload.get("gender")
    attendance = payload.get("attendance")

    if name is None and gender is None and attendance is None:
        return jsonify({"error":"no fields to update"}), 400

    # Build update query dynamically
    set_parts = []
    args = []
    if name is not None:
        set_parts.append("name=%s"); args.append(name)
    if gender is not None:
        set_parts.append("gender=%s"); args.append(gender)
    if attendance is not None:
        set_parts.append("attendance=%s"); args.append(attendance)

    args.append(c_id)
    sql = f"UPDATE classmates SET {', '.join(set_parts)} WHERE id=%s RETURNING id, name, gender, attendance"

    try:
        with get_conn() as conn:
            with conn.cursor() as cur:
                cur.execute(sql, args)
                row = cur.fetchone()
                if not row:
                    return jsonify({"error":"not found"}), 404
                conn.commit()
                return jsonify(row)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    port = int(os.getenv("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)
