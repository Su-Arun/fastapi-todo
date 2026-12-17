from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.database.core import Base, get_db
from app.main import app


def make_client() -> TestClient:
    engine = create_engine(
        "sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool
    )
    Base.metadata.create_all(engine)
    Session = sessionmaker(bind=engine)

    def override():
        db = Session()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override
    return TestClient(app)


def test_user_and_todo_flow():
    client = make_client()
    r = client.post(
        "/users",
        json={"email": "a@b.com", "password": "pw", "first_name": "A", "last_name": "B"},
    )
    assert r.status_code == 201
    user_id = r.json()["id"]

    r = client.post("/todos", json={"user_id": user_id, "description": "write tests"})
    assert r.status_code == 201
    todo_id = r.json()["id"]

    r = client.put(f"/todos/{todo_id}", json={"is_completed": True})
    assert r.status_code == 200
    assert r.json()["completed_at"] is not None

    assert len(client.get("/todos", params={"user_id": user_id}).json()) == 1
    assert client.get(f"/users/{user_id}").json()["email"] == "a@b.com"
