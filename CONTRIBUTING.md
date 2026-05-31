# Contributing to AquaAlert Hyderabad 💧

Thanks for your interest in contributing! AquaAlert is a civic-tech project built to help Hyderabad residents report and track water supply issues. Every contribution — bug fix, feature, or documentation improvement — helps make it more useful for the community.

---

## Table of Contents

- [Getting Started](#getting-started)
- [Project Structure](#project-structure)
- [Development Setup](#development-setup)
- [How to Contribute](#how-to-contribute)
- [Coding Guidelines](#coding-guidelines)
- [Commit Message Format](#commit-message-format)
- [Submitting a Pull Request](#submitting-a-pull-request)
- [Reporting Bugs](#reporting-bugs)
- [Suggesting Features](#suggesting-features)

---

## Getting Started

1. **Fork** the repository on GitHub.
2. **Clone** your fork locally:
   ```bash
   git clone https://github.com/your-username/aquaalert.git
   cd aquaalert
   ```
3. Follow the [Development Setup](#development-setup) steps below.
4. Create a **feature branch** before making any changes:
   ```bash
   git checkout -b feature/your-feature-name
   ```

---

## Project Structure

```
aquaalert/
├── app.py              # Flask app — routes and DB logic
├── schema.sql          # MySQL schema (complaints table)
├── requirements.txt    # Python dependencies
├── templates/
│   ├── base.html       # Shared layout (navbar, fonts, Bootstrap)
│   ├── index.html      # Home page — ward heatmap
│   ├── report.html     # Complaint submission form
│   ├── track.html      # Complaint status tracker
│   └── dashboard.html  # Officer admin dashboard
└── {templates,static/  # Static assets (CSS/JS) — see css,js subfolders
```

---

## Development Setup

### Prerequisites

- Python 3.8+
- MySQL 8.0+ (or MariaDB 10.4+)
- pip

### Steps

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Set up the database:**
   ```bash
   mysql -u root -p < schema.sql
   ```

3. **Configure your DB credentials** in `app.py`:
   ```python
   DB_CONFIG = {
       "host": "localhost",
       "user": "root",
       "password": "your_password_here",
       "database": "aquaalert_db"
   }
   ```
   > ⚠️ Never commit real credentials. Use environment variables for any shared or production setup.

4. **Run the app:**
   ```bash
   python app.py
   ```
   Visit `http://127.0.0.1:5000` in your browser.

---

## How to Contribute

### Bug Fixes
- Check the issue tracker first to see if it's already reported.
- Open an issue describing the bug before sending a PR, unless it's trivial.

### New Features
- Open an issue or discussion to propose the feature before building it — this avoids wasted effort.
- Keep features scoped: small, focused PRs are easier to review and merge.

### Templates / Frontend
- All templates extend `base.html`. Keep styling consistent with Bootstrap 5 and the existing Syne + DM Sans font stack.
- Avoid adding new third-party JS libraries without discussion.

### Database Changes
- Any schema changes must be reflected in `schema.sql` with a clear comment explaining the change.
- Ensure backwards-compatible migrations where possible.

### API Endpoints
- New routes go in `app.py`. Follow the existing pattern: open a DB connection, query, close, return.
- JSON endpoints should be prefixed with `/api/`.

---

## Coding Guidelines

- **Python:** Follow [PEP 8](https://peps.python.org/pep-0008/). Keep functions short and focused.
- **HTML templates:** Use 2-space indentation. Keep Jinja2 logic minimal — push logic to `app.py`.
- **SQL:** Write queries in uppercase keywords (`SELECT`, `WHERE`, etc.).
- **Security:** Never interpolate user input directly into SQL strings — always use parameterised queries (`%s` placeholders with `mysql.connector`).
- **Secret key:** The `app.secret_key` must be changed and sourced from an environment variable before any public deployment.

---

## Commit Message Format

Use short, imperative-tense messages:

```
Add ward filter to dashboard
Fix status update not reflecting on track page
Update schema to add officer_notes column
```

For larger changes, add a body:

```
Refactor DB connection handling

Replace inline get_db() calls with a context manager to ensure
connections are always closed, even on exceptions.
```

---

## Submitting a Pull Request

1. Make sure the app runs without errors locally.
2. Test your changes manually across the relevant pages (`/`, `/report`, `/track`, `/dashboard`).
3. Push your branch and open a PR against `main`.
4. In the PR description, explain **what** you changed and **why**.
5. Link the related issue if one exists (e.g. `Closes #12`).

---

## Reporting Bugs

Open a GitHub issue with:

- A clear title (e.g. *"Track page crashes when complaint ID has lowercase letters"*)
- Steps to reproduce
- Expected vs actual behaviour
- Your OS, Python version, and MySQL version

---

## Suggesting Features

Open a GitHub issue with the `enhancement` label. Describe:

- The problem it solves for citizens or officers
- A rough idea of how it might work
- Any alternatives you considered

---

Built with ❤️ for Hyderabad. Let's keep the water flowing — and the complaints resolved.
