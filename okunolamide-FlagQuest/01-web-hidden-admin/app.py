from flask import Flask, request, render_template
import sqlite3, os

DB_PATH = os.path.join(os.path.dirname(__file__), "site.db")
FLAG = os.getenv("FLAG", "HTB{SQLi_bypass_admin_panel}")
app = Flask(__name__)

def init_db():
    if not os.path.exists(DB_PATH):
        conn = sqlite3.connect(DB_PATH)
        c = conn.cursor()
        c.execute("CREATE TABLE users (id INTEGER PRIMARY KEY, username TEXT, password TEXT);")
        c.execute("INSERT INTO users (username, password) VALUES ('admin', 'password');")
        c.execute("INSERT INTO users (username, password) VALUES ('guest', 'guest');")
        conn.commit()
        conn.close()

@app.route("/", methods=["GET"])
def index():
    return render_template("login.html")

@app.route("/login", methods=["POST"])
def login():
    username = request.form.get("username", "")
    password = request.form.get("password", "")
    query = "SELECT * FROM users WHERE username='" + username + "' AND password='" + password + "'"
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    try:
        c.execute(query)
        row = c.fetchone()
    except Exception:
        row = None
    finally:
        conn.close()
    if row:
        return render_template("admin.html", flag=FLAG, user=row[1])
    return render_template("login.html", error="Invalid credentials.")

if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=1337, debug=False)
