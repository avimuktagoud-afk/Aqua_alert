from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
import mysql.connector
import uuid
from datetime import datetime

app = Flask(__name__)
app.secret_key = "aquaalert_secret_2024"

DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "root",  # Change to your MySQL password
    "database": "aquaalert_db"
}

def get_db():
    return mysql.connector.connect(**DB_CONFIG)

# ── Home / Heatmap ──────────────────────────────────────────────
@app.route("/")
def index():
    db = get_db()
    cur = db.cursor(dictionary=True)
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
    return render_template("index.html", ward_data=ward_data,
                           total=total, resolved=resolved, pending=pending)

# ── Report Complaint ─────────────────────────────────────────────
@app.route("/report", methods=["GET", "POST"])
def report():
    if request.method == "POST":
        complaint_id = str(uuid.uuid4())[:8].upper()
        name     = request.form["name"]
        phone    = request.form["phone"]
        ward     = request.form["ward"]
        area     = request.form["area"]
        issue    = request.form["issue"]
        details  = request.form["details"]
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
    return render_template("report.html")

# ── Track Complaint ──────────────────────────────────────────────
@app.route("/track", methods=["GET", "POST"])
def track():
    complaint = None
    cid = request.args.get("cid") or (request.form.get("cid") if request.method == "POST" else None)
    if cid:
        db = get_db()
        cur = db.cursor(dictionary=True)
        cur.execute("SELECT * FROM complaints WHERE complaint_id=%s", (cid.upper(),))
        complaint = cur.fetchone()
        cur.close(); db.close()
    return render_template("track.html", complaint=complaint, searched=bool(cid))

# ── Admin Dashboard ──────────────────────────────────────────────
@app.route("/dashboard")
def dashboard():
    db = get_db()
    cur = db.cursor(dictionary=True)
    cur.execute("SELECT * FROM complaints ORDER BY created_at DESC")
    complaints = cur.fetchall()
    cur.close(); db.close()
    return render_template("dashboard.html", complaints=complaints)

@app.route("/update_status/<cid>", methods=["POST"])
def update_status(cid):
    status = request.form["status"]
    db = get_db()
    cur = db.cursor()
    cur.execute("UPDATE complaints SET status=%s WHERE complaint_id=%s", (status, cid))
    db.commit(); cur.close(); db.close()
    flash(f"Status updated for #{cid}", "success")
    return redirect(url_for("dashboard"))

# ── Ward Data API (for heatmap) ──────────────────────────────────
@app.route("/api/wards")
def api_wards():
    db = get_db()
    cur = db.cursor(dictionary=True)
    cur.execute("SELECT ward, COUNT(*) AS total FROM complaints GROUP BY ward")
    data = cur.fetchall()
    cur.close(); db.close()
    return jsonify(data)

if __name__ == "__main__":
    app.run(debug=True)
