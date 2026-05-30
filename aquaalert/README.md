# 💧 AquaAlert Hyderabad
### CivicTech Hackathon Project – Water Supply Complaint Tracker

---

## 🚀 Setup Instructions

### Step 1 – Install Python packages
```
pip install -r requirements.txt
```

### Step 2 – Set up MySQL database
Open MySQL Workbench or terminal and run:
```
source schema.sql
```
Or copy-paste the contents of `schema.sql` into your MySQL client.

### Step 3 – Configure your DB password
Open `app.py` and find this section:
```python
DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "",   ← put your MySQL password here
    "database": "aquaalert_db"
}
```

### Step 4 – Run the app
```
python app.py
```
Then open: **http://127.0.0.1:5000**

---

## 📄 Pages

| URL          | Page                        |
|--------------|-----------------------------|
| `/`          | Home – Ward Heatmap         |
| `/report`    | Submit a new complaint      |
| `/track`     | Track complaint by ID       |
| `/dashboard` | Officer admin dashboard     |

---

## 🛠 Tech Stack
- **Backend:** Python + Flask
- **Database:** MySQL
- **Frontend:** HTML + Bootstrap 5 + Vanilla JS
- **Fonts:** Syne + DM Sans (Google Fonts)

---

## 💡 Features
- Citizens report water issues with ward/area details
- Auto-generated unique complaint ID
- Real-time status tracking (Received → Assigned → In Progress → Resolved)
- Ward-wise complaint heatmap on homepage
- Officer dashboard with filter + search
- Status update directly from dashboard

---

Built for **Hyderabad CivicTech Hackathon 2024** 🏆
