# ── AquaAlert Hyderabad — Dockerfile ────────────────────────────
# Multi-stage-friendly single image for development & production.
# Requires an external MySQL instance (see docker-compose or .env).
# ────────────────────────────────────────────────────────────────

FROM python:3.11-slim

# Metadata
LABEL maintainer="aquaalert-team"
LABEL description="AquaAlert Hyderabad – Water Supply Complaint Tracker"
LABEL version="1.0.0"

# ── System dependencies ──────────────────────────────────────────
RUN apt-get update && apt-get install -y --no-install-recommends \
        default-libmysqlclient-dev \
        gcc \
    && rm -rf /var/lib/apt/lists/*

# ── App working directory ────────────────────────────────────────
WORKDIR /app

# ── Install Python dependencies first (layer-cache friendly) ────
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# ── Copy application source ──────────────────────────────────────
COPY . .

# ── Non-root user for security ───────────────────────────────────
RUN adduser --disabled-password --gecos "" appuser \
    && chown -R appuser /app
USER appuser

# ── Runtime configuration ────────────────────────────────────────
ENV FLASK_ENV=production
ENV FLASK_DEBUG=0
EXPOSE 5000

# ── Entrypoint ───────────────────────────────────────────────────
# Uses gunicorn for production; falls back to flask dev server if
# gunicorn is not installed (add gunicorn to requirements.txt for prod).
CMD ["python", "app.py"]
