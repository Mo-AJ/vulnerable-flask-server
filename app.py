import sqlite3
from datetime import datetime
from flask import Flask, request

app = Flask(__name__)
DB = "data.db"


def init_db():
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute("CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, username TEXT, password TEXT)")
    c.executemany("INSERT INTO users (username, password) VALUES (?, ?)", [
        ("Huda", "huda123"),
        ("Zainab", "zainab123"),
        ("AJ", "aj123"),
    ])
    conn.commit()
    conn.close()


def get_db():
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    return conn


STYLE = """
<style>
  body { font-family: monospace; max-width: 500px; margin: 60px auto; background: #111; color: #0f0; text-align: center; }
  input { background: #222; color: #0f0; border: 1px solid #0f0; padding: 10px; margin: 5px; font-size: 1em; }
  button { background: #0f0; color: #111; border: none; padding: 12px 24px; cursor: pointer; font-weight: bold; font-size: 1em; margin-top: 10px; }
  .unlocked { color: #0f0; font-size: 2.5em; margin: 30px 0; }
  .meta { color: #888; font-size: 0.9em; }
  .error { color: red; }
</style>
"""


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "GET":
        return f"""<html><body>{STYLE}
        <h1>Smart Door Lock</h1>
        <p class="meta">IoT Control Panel</p>
        <form method="POST">
            <input name="username" placeholder="Username"><br>
            <input name="password" type="password" placeholder="Password"><br>
            <button type="submit">Login</button>
        </form>
        </body></html>"""

    username = request.form.get("username", "")
    password = request.form.get("password", "")
    conn = get_db()
    # INTENTIONALLY VULNERABLE — DO NOT USE IN PRODUCTION
    query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'"
    try:
        user = conn.execute(query).fetchone()
    except Exception:
        user = None
    finally:
        conn.close()

    if user:
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        return f"""<html><body>{STYLE}
        <h1>Smart Door Lock</h1>
        <p>Welcome, <b>{user['username']}</b></p>
        <div class="unlocked">DOOR UNLOCKED.</div>
        <p class="meta">Unlocked at {now}</p>
        </body></html>"""

    return f"""<html><body>{STYLE}
    <h1>Smart Door Lock</h1>
    <p class="error">Invalid credentials. Door remains LOCKED.</p>
    <form method="POST">
        <input name="username" placeholder="Username"><br>
        <input name="password" type="password" placeholder="Password"><br>
        <button type="submit">Login</button>
    </form>
    </body></html>"""


if __name__ == "__main__":
    import os
    if os.path.exists(DB):
        os.remove(DB)
    init_db()
    print("[*] Users: Huda, Zainab, AJ")
    print("[*] VULNERABLE server on http://0.0.0.0:9847")
    app.run(host="0.0.0.0", port=9847, debug=True)
