import sqlite3
from flask import Flask, request, jsonify

app = Flask(__name__)
DB = "data.db"


def init_db():
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute("CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, name TEXT, email TEXT, password TEXT)")
    # Seed data
    c.executemany("INSERT INTO users (name, email, password) VALUES (?, ?, ?)", [
        ("alice", "alice@example.com", "password123"),
        ("bob", "bob@example.com", "hunter2"),
        ("charlie", "charlie@example.com", "qwerty"),
        ("diana", "diana@example.com", "letmein"),
        ("eve", "eve@example.com", "trustno1"),
    ])
    conn.commit()
    conn.close()


@app.route("/")
def index():
    return "<h1>User Lookup</h1><p>GET /search?name=alice</p>"


@app.route("/search")
def search():
    name = request.args.get("name", "")
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    # INTENTIONALLY VULNERABLE - DO NOT USE IN PRODUCTION
    query = f"SELECT * FROM users WHERE name = '{name}'"
    try:
        results = conn.execute(query).fetchall()
        return jsonify([dict(r) for r in results])
    except Exception as e:
        return jsonify({"error": str(e)}), 400
    finally:
        conn.close()


if __name__ == "__main__":
    import os
    if os.path.exists(DB):
        os.remove(DB)
    init_db()
    print(f"[*] Database seeded with 5 users")
    print(f"[*] Server starting on http://0.0.0.0:5000")
    app.run(host="0.0.0.0", port=5000, debug=True)
