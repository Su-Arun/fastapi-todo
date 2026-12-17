import uuid
from datetime import datetime, timezone

from fastapi import HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.entities.todo import Todo
from app.entities.user import User
from app.schemas.todo import TodoCreate, TodoUpdate


def list_todos(db: Session, user_id: uuid.UUID | None = None) -> list[Todo]:
    stmt = select(Todo)
    if user_id:
        stmt = stmt.where(Todo.user_id == user_id)
    return list(db.scalars(stmt))


def get_todo(db: Session, todo_id: uuid.UUID) -> Todo:
    todo = db.get(Todo, todo_id)
    if todo is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Todo not found")
    return todo


def create_todo(db: Session, data: TodoCreate) -> Todo:
    if db.get(User, data.user_id) is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "User not found")
    todo = Todo(**data.model_dump())
    db.add(todo)
    db.commit()
    db.refresh(todo)
    return todo


def update_todo(db: Session, todo_id: uuid.UUID, data: TodoUpdate) -> Todo:
    todo = get_todo(db, todo_id)
    changes = data.model_dump(exclude_unset=True)
    for field, value in changes.items():
        setattr(todo, field, value)
    if "is_completed" in changes:
        todo.completed_at = datetime.now(timezone.utc) if todo.is_completed else None
    db.commit()
    db.refresh(todo)
    return todo
