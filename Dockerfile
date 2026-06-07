# syntax=docker/dockerfile:1

# ---- Stage 1: build the React/Vite frontend ----
FROM node:20-alpine AS frontend
WORKDIR /fe
COPY frontend/package.json frontend/package-lock.json ./
RUN npm ci
COPY frontend/ ./
RUN npm run build

# ---- Stage 2: FastAPI backend serving the built frontend ----
FROM python:3.11-slim AS runtime
ENV PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    STATIC_DIR=/app/static \
    # Default to a writable path; many platforms mount root read-only (only /tmp writable).
    # Ephemeral — override DATABASE_URL with a Postgres URL for persistence.
    DATABASE_URL=sqlite+aiosqlite:////tmp/dashboard.db
WORKDIR /app/backend

COPY backend/ ./
RUN pip install .

# Built SPA from stage 1, served by FastAPI (see app/main.py:_mount_frontend)
COPY --from=frontend /fe/dist /app/static

EXPOSE 8000
# Honor the platform-provided $PORT, default to 8000.
CMD ["sh", "-c", "uvicorn app.main:app --host 0.0.0.0 --port ${PORT:-8000}"]
