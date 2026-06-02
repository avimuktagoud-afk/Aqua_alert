from flask import Flask, render_template, request, redirect, url_for, flash, jsonify, session
from functools import wraps
import psycopg2
import psycopg2.extras
import uuid
import os
import logging
from datetime import datetime

# Enable logging so errors show in Hugging Face logs
logging.basicConfig(level=logging.DEBUG)

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "aquaalert_secret_2024")
app.config["SESSION_COOKIE_SAMESITE"] = "None"
app.config["SESSION_COOKIE_SECURE"] = True

    
# ── Admin credentials ────────────────────────────────────────────
ADMIN_USERNAME = "admin"
ADMIN_PASSWORD = "aquaalert@2024"

# ── Database connection ──────────────────────────────────────────
DATABASE_URL = os.environ.get("DATABASE_URL")

if not DATABASE_URL:
    logging.error("DATABASE_URL environment variable is not set!")

def get_db():
    logging.debug(f"Connecting to database...")
    conn = psycopg2.connect(DATABASE_URL)
    logging.debug("Database connection successful!")
    return conn

def init_db():
    try:
        db = get_db()
        cur = db.cursor()
        cur.execute("""
            CREATE TABLE IF NOT EXISTS complaints (
                id          SERIAL PRIMARY KEY,
                complaint_id TEXT UNIQUE NOT NULL,
                name        TEXT NOT NULL,
                phone       TEXT NOT NULL,
                ward        TEXT NOT NULL,
                area        TEXT NOT NULL,
                issue_type  TEXT NOT NULL,
                details     TEXT,
                status      TEXT DEFAULT 'Received',
                created_at  TIMESTAMP DEFAULT NOW()
            )
        """)
        db.commit()
        cur.close()
        db.close()
        logging.info("Database initialized successfully!")
    except Exception as e:
        logging.error(f"Database init failed: {e}")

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
    try:
        db = get_db()
        cur = db.cursor(cursor_factory=psycopg2.extras.RealDictCursor)
        cur.execute("""
            SELECT ward, COUNT(*) AS total,
                   SUM(CASE WHEN status='Resolved' THEN 1 ELSE 0 END) AS resolved
            FROM complaints
            GROUP BY ward
            ORDER BY total DESC
        """)
        ward_data = cur.fetchall()
        cur.execute("SELECT COUNT(*) AS total FROM complaints")
        total = cur.fetchone()["total"]
        cur.execute("SELECT COUNT(*) AS resolved FROM complaints WHERE status='Resolved'")
        resolved = cur.fetchone()["resolved"]
        cur.execute("SELECT COUNT(*) AS pending FROM complaints WHERE status != 'Resolved'")
        pending = cur.fetchone()["pending"]
        cur.close(); db.close()
    except Exception as e:
        logging.error(f"Index error: {e}")
        ward_data = []; total = 0; resolved = 0; pending = 0
    return render_template("index.html", ward_data=ward_data,
                       total=total, resolved=resolved, pending=pending,
                       complaints_json=[])

# ── Report Complaint ─────────────────────────────────────────────
@app.route("/report", methods=["GET", "POST"])
def report():
    if request.method == "POST":
        try:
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
                VALUES (%s,%s,%s,%s,%s,%s,%s,'Received', NOW())
            """, (complaint_id, name, phone, ward, area, issue, details))
            db.commit(); cur.close(); db.close()
            flash(f"Complaint registered! Your ID: {complaint_id}", "success")
            return redirect(url_for("track", cid=complaint_id))
        except Exception as e:
            logging.error(f"Report error: {e}")
            flash("Something went wrong. Please try again.", "error")
    return render_template("report.html")

# ── Track Complaint ──────────────────────────────────────────────
@app.route("/track", methods=["GET", "POST"])
def track():
    complaint = None
    cid = request.args.get("cid") or (request.form.get("cid") if request.method == "POST" else None)
    if cid:
        try:
            db = get_db()
            cur = db.cursor(cursor_factory=psycopg2.extras.RealDictCursor)
            cur.execute("SELECT * FROM complaints WHERE complaint_id=%s", (cid.upper(),))
            complaint = cur.fetchone()
            cur.close(); db.close()
        except Exception as e:
            logging.error(f"Track error: {e}")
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
    try:
        db = get_db()
        cur = db.cursor(cursor_factory=psycopg2.extras.RealDictCursor)
        cur.execute("SELECT * FROM complaints ORDER BY created_at DESC")
        complaints = cur.fetchall()
        cur.close(); db.close()
    except Exception as e:
        logging.error(f"Dashboard error: {e}")
        complaints = []
    return render_template("dashboard.html", complaints=complaints)

@app.route("/update_status/<cid>", methods=["POST"])
@login_required
def update_status(cid):
    status = request.form["status"]
    try:
        db = get_db()
        cur = db.cursor()
        cur.execute("UPDATE complaints SET status=%s WHERE complaint_id=%s", (status, cid))
        db.commit(); cur.close(); db.close()
        flash(f"Status updated for #{cid}", "success")
    except Exception as e:
        logging.error(f"Update status error: {e}")
        flash("Something went wrong.", "error")
    return redirect(url_for("dashboard"))

# ── Ward Data API (for heatmap) ──────────────────────────────────
@app.route("/api/wards")
def api_wards():
    try:
        db = get_db()
        cur = db.cursor(cursor_factory=psycopg2.extras.RealDictCursor)
        cur.execute("SELECT ward, COUNT(*) AS total FROM complaints GROUP BY ward")
        data = cur.fetchall()
        cur.close(); db.close()
    except Exception as e:
        logging.error(f"API wards error: {e}")
        data = []
    return jsonify(data)

# ── Start ────────────────────────────────────────────────────────
init_db()

if __name__ == "__main__":
    app.run(debug=True)