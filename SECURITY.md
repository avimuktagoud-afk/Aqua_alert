# Security Policy

## Supported Versions

| Version | Supported |
|---------|-----------|
| 1.0.x   | ✅ Yes     |
| < 1.0   | ❌ No      |

---

## Reporting a Vulnerability

We take security seriously. If you discover a vulnerability in AquaAlert, **please do not open a public GitHub issue.**

### How to report

Email us at: **security@aquaalert.example.com** *(replace with your actual contact)*

Please include:
- A clear description of the vulnerability
- Steps to reproduce it
- Potential impact (data exposure, privilege escalation, etc.)
- Any suggested fix, if you have one

### What to expect

| Timeline | Action |
|----------|--------|
| Within **48 hours** | Acknowledgement of your report |
| Within **7 days** | Initial assessment and severity rating |
| Within **30 days** | Patch released (for confirmed critical/high issues) |
| After patch | Credit in `CHANGELOG.md` (if you wish) |

---

## Known Security Considerations

The following are known limitations of the current v1.0 release:

1. **No authentication on the officer dashboard** — `/dashboard` and `/update_status` are publicly accessible. Do not deploy to a public server without adding authentication (e.g., Flask-Login).
2. **Hardcoded secret key** — `app.secret_key` in `app.py` must be replaced with a strong random value via an environment variable before production use.
3. **DB credentials in source** — `DB_CONFIG` in `app.py` should be loaded from environment variables (`.env`), not committed to source control.
4. **Debug mode** — `app.run(debug=True)` must be set to `False` in production.

See `.env.example` for the recommended environment-variable approach.

---

## Out of Scope

- Issues in third-party dependencies (report those to their maintainers directly)
- Social engineering attacks
- Physical security
