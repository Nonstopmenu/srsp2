# Salon Booking System — Backend (FastAPI) — Project Scaffold

This archive contains a complete scaffold for the "Система онлайн-записи в салон красоты"
project integrating SRS1 requirements and SRS2 deliverables.

## What is included
- `app/` — FastAPI backend with modular structure:
  - `auth`, `booking`, `services`, `masters`, `reviews`, `admin`, `notifications`
- `sql/` — DB init SQL and seeds
- `tests/` — basic pytest tests
- `Dockerfile` and `docker-compose.yml`
- `seed_data.py` — script to populate DB for manual runs (uses asyncpg/psycopg2 when you run locally)
- `openapi.yaml` — exported OpenAPI spec (FastAPI will auto-generate when running)
- `README.md` — this file

## How to run (development, locally)
1. Install Python 3.10+.
2. Create virtual env and install dependencies:
   ```
   python -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```
3. Start a Postgres instance (docker-compose is provided):
   ```
   docker-compose up -d
   ```
4. Run the app:
   ```
   uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
   ```
5. Open docs:
   - Swagger UI: http://localhost:8000/docs
   - ReDoc: http://localhost:8000/redoc

## Docker
Build and run with docker-compose:
```
docker-compose up --build
```

## Notes
This scaffold implements:
- All major modules (Auth, Booking, Services, Master, Review, Admin, Notification)
- PostgreSQL schema (sql/init.sql)
- Environment-driven configuration via `.env` or docker-compose environment
- Basic tests (pytest) for core flows

Some parts are intentionally minimal (mock notifications, simplified auth tokens).
They are designed to be extended into a full solution.

Finally — good luck! If you want, I can:
- Add full Alembic migrations
- Expand tests to full integration tests
- Implement frontend stub

