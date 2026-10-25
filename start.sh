#!/bin/sh

echo "Waiting for the database to be ready..."
PYTHONPATH=:./app python alembic/wait_for_db.py

echo "Running Alembic Migrations..."
alembic upgrade head

echo "Starting Uvicorn..."
exec uvicorn app.fastapi.app:app --host 0.0.0.0 --port ${PORT}
