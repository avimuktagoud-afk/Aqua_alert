from flask import Flask, render_template, request, redirect, url_for, flash, jsonify, session
from functools import wraps
import sqlite3
import uuid
import os
from datetime import datetime

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "aquaalert_secret_2024")
app.config["SESSION_COOKIE_SAMESITE"] = "None"
app.config["SESSION_COOKIE_SECURE"] = True

# ── Admin credentials ────────────────────────────────────────────
ADMIN_USERNAME = "admin"
ADMIN_PASSWORD = "aquaalert@2024"

# SQLite DB file path (works on Hugging Face Spaces)
DB_PATH = "aquaalert.db"

def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    """Create the complaints table if it doesn't exist yet."""
    db = get_db()
    cur = db.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS complaints (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            complaint_id TEXT UNIQUE NOT NULL,
            name        TEXT NOT NULL,
            phone       TEXT NOT NULL,
            ward        TEXT NOT NULL,
            area        TEXT NOT NULL,
            issue_type  TEXT NOT NULL,
            details     TEXT,
            status      TEXT DEFAULT 'Received',
            created_at  TEXT DEFAULT (datetime('now'))
        )
    """)
    db.commit()
    cur.close()
    db.close()

def login_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if not session.get("admin_logged_in"):
            flash("Please log in to access the officer dashboard.", "warning")
            return redirect(url_for("login"))
        return f(*args, **kwargs)
    return decorated

# ── Home / Heatmap ──────────────────────────────────────────────
@app.route("/")
def index():
    db = get_db()
    cur = db.cursor()
    cur.execute("""
        SELECT ward, COUNT(*) AS total,
               SUM(CASE WHEN status='Resolved' THEN 1 ELSE 0 END) AS resolved
        FROM complaints
        GROUP BY ward
        ORDER BY total DESC
    """)
    ward_data = [dict(row) for row in cur.fetchall()]

    cur.execute("SELECT COUNT(*) AS total FROM complaints")
    total = cur.fetchone()["total"]

    cur.execute("SELECT COUNT(*) AS resolved FROM complaints WHERE status='Resolved'")
    resolved = cur.fetchone()["resolved"]

    cur.execute("SELECT COUNT(*) AS pending FROM complaints WHERE status != 'Resolved'")
    pending = cur.fetchone()["pending"]

    cur.close(); db.close()
    return render_template("index.html", ward_data=ward_data,
                           total=total, resolved=resolved, pending=pending)

# ── Report Complaint ─────────────────────────────────────────────
@app.route("/report", methods=["GET", "POST"])
def report():
    if request.method == "POST":
        complaint_id = str(uuid.uuid4())[:8].upper()
        name    = request.form["name"]
        phone   = request.form["phone"]
        ward    = request.form["ward"]
        area    = request.form["area"]
        issue   = request.form["issue"]
        details = request.form["details"]

        db = get_db()
        cur = db.cursor()
        cur.execute("""
            INSERT INTO complaints
              (complaint_id, name, phone, ward, area, issue_type, details, status, created_at)
            VALUES (?,?,?,?,?,?,?,'Received', datetime('now'))
        """, (complaint_id, name, phone, ward, area, issue, details))
        db.commit(); cur.close(); db.close()

        flash(f"Complaint registered! Your ID: {complaint_id}", "success")
        return redirect(url_for("track", cid=complaint_id))
    return render_template("report.html")

# ── Track Complaint ──────────────────────────────────────────────
@app.route("/track", methods=["GET", "POST"])
def track():
    complaint = None
    cid = request.args.get("cid") or (request.form.get("cid") if request.method == "POST" else None)
    if cid:
        db = get_db()
        cur = db.cursor()
        cur.execute("SELECT * FROM complaints WHERE complaint_id=?", (cid.upper(),))
        row = cur.fetchone()
        complaint = dict(row) if row else None
        cur.close(); db.close()
    return render_template("track.html", complaint=complaint, searched=bool(cid))

# ── Admin Login ──────────────────────────────────────────────────
@app.route("/login", methods=["GET", "POST"])
def login():
    if session.get("admin_logged_in"):
        return redirect(url_for("dashboard"))
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")
        if username == ADMIN_USERNAME and password == ADMIN_PASSWORD:
            session["admin_logged_in"] = True
            session["admin_user"] = username
            flash("Welcome back, Officer!", "success")
            return redirect(url_for("dashboard"))
        else:
            flash("Invalid username or password.", "error")
    return render_template("login.html")

@app.route("/logout")
def logout():
    session.clear()
    flash("You have been logged out.", "success")
    return redirect(url_for("index"))

# ── Admin Dashboard (protected) ──────────────────────────────────
@app.route("/dashboard")
@login_required
def dashboard():
    db = get_db()
    cur = db.cursor()
    cur.execute("SELECT * FROM complaints ORDER BY created_at DESC")
    complaints = [dict(row) for row in cur.fetchall()]
    cur.close(); db.close()
    return render_template("dashboard.html", complaints=complaints)

@app.route("/update_status/<cid>", methods=["POST"])
@login_required
def update_status(cid):
    status = request.form["status"]
    db = get_db()
    cur = db.cursor()
    cur.execute("UPDATE complaints SET status=? WHERE complaint_id=?", (status, cid))
    db.commit(); cur.close(); db.close()
    flash(f"Status updated for #{cid}", "success")
    return redirect(url_for("dashboard"))

# ── Ward Data API (for heatmap) ──────────────────────────────────
@app.route("/api/wards")
def api_wards():
    db = get_db()
    cur = db.cursor()
    cur.execute("SELECT ward, COUNT(*) AS total FROM complaints GROUP BY ward")
    data = [dict(row) for row in cur.fetchall()]
    cur.close(); db.close()
    return jsonify(data)

# ── Start ────────────────────────────────────────────────────────
init_db()  # runs at module level so gunicorn triggers it too

if __name__ == "__main__":
    app.run(debug=True)