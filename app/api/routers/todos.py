import uuid

from fastapi import APIRouter, status

from app.database.core import DBSession
from app.schemas.todo import TodoCreate, TodoRead, TodoUpdate
from app.services import todo as service

router = APIRouter(prefix="/todos", tags=["todos"])


@router.get("", response_model=list[TodoRead])
def list_todos(db: DBSession, user_id: uuid.UUID | None = None):
    return service.list_todos(db, user_id)


@router.get("/{todo_id}", response_model=TodoRead)
def get_todo(todo_id: uuid.UUID, db: DBSession):
    return service.get_todo(db, todo_id)


@router.post("", response_model=TodoRead, status_code=status.HTTP_201_CREATED)
def create_todo(data: TodoCreate, db: DBSession):
    return service.create_todo(db, data)


@router.put("/{todo_id}", response_model=TodoRead)
def update_todo(todo_id: uuid.UUID, data: TodoUpdate, db: DBSession):
    return service.update_todo(db, todo_id, data)
