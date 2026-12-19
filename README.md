# Todo API

FastAPI + SQLAlchemy + SQLite.

## Structure

```
app/
  main.py          # app factory, routers, startup
  core/            # config, logging, rate limiting
  database/        # engine, session, Base
  entities/        # SQLAlchemy models
  schemas/         # Pydantic request/response models
  services/        # business logic
  api/routers/     # HTTP endpoints
tests/
```

## Run

```
pip install -r requirements.txt
copy .env.example .env
uvicorn app.main:app --reload
```

Docs: http://127.0.0.1:8000/docs. Tests: `pytest`.

## Docker

Requires the frontend repo at `../todo-frontend`.

```
docker compose up --build
```

App: http://localhost:8000 (frontend; API proxied under `/api`, docs at `/api/docs`). SQLite data persists in the `todo-data` volume.
