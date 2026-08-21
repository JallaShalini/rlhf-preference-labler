#!/bin/sh
set -e

python scripts/wait_for_db.py
alembic upgrade head
python scripts/seed_database.py

exec uvicorn app.main:app --host 0.0.0.0 --port ${APP_PORT:-8000}
