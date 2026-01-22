#!/bin/bash

echo "Starting Chat API Backend..."

# Wait for PostgreSQL to be ready
echo "Waiting for PostgreSQL..."
while ! nc -z postgres 5432; do
    sleep 0.5
done
echo "PostgreSQL is up and running!"

# Run database migrations
echo "Running database migrations..."
alembic downgrade base
alembic upgrade head

# Initialize database with test data in development
if [ "$ENVIRONMENT" = "development" ]; then
    echo "Initializing database with test data..."
    python -c "
from app.db.session import SessionLocal
from app.db.init_db import init_db

db = SessionLocal()
try:
    init_db(db)
    print('Database initialized with test data.')
except Exception as e:
    print(f'Error initializing database: {e}')
finally:
    db.close()
"
fi

# Start the FastAPI application
echo "Starting FastAPI application..."
exec uvicorn app.main:app \
    --host 0.0.0.0 \
    --port 8000 \
    --reload