# Changelog

All notable changes to **AquaAlert Hyderabad** are documented here.  
Format follows [Keep a Changelog](https://keepachangelog.com/en/1.0.0/).  
Versioning follows [Semantic Versioning](https://semver.org/).

---

## [Unreleased]
### Planned
- SMS/email notifications when complaint status changes
- Photo attachment support on complaint submission form
- Map-based ward selector using Leaflet.js
- User authentication for the officer dashboard
- Export dashboard data to CSV/PDF

---

## [1.0.0] – 2026-05-30
### Added
- Initial public release for Hyderabad CivicTech Hackathon 2024
- **Home page** — ward-wise complaint heatmap powered by the `/api/wards` endpoint
- **Report page** — citizen complaint form with auto-generated unique 8-char ID
- **Track page** — look up any complaint by ID, showing full status timeline
- **Officer Dashboard** — paginated complaint table with inline status updates
- Four complaint statuses: `Received → Assigned → In Progress → Resolved`
- MySQL schema (`schema.sql`) with 10 sample complaints across Hyderabad wards
- Bootstrap 5 responsive UI with Syne + DM Sans typography
- Flash message feedback on complaint submission and status updates
- `/api/wards` JSON endpoint for heatmap data
- `requirements.txt` with `flask` and `mysql-connector-python`
- `README.md` with full local setup guide

---

## [0.1.0] – 2026-05-20 *(Internal Prototype)*
### Added
- Proof-of-concept Flask app with single-page complaint form
- Hardcoded in-memory complaint list (no database)
- Basic Bootstrap layout

---

[Unreleased]: https://github.com/your-username/aquaalert/compare/v1.0.0...HEAD
[1.0.0]: https://github.com/your-username/aquaalert/releases/tag/v1.0.0
[0.1.0]: https://github.com/your-username/aquaalert/releases/tag/v0.1.0
