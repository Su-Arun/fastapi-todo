import uuid
from datetime import datetime

from pydantic import BaseModel, ConfigDict

from app.entities.todo import Priority


class TodoCreate(BaseModel):
    user_id: uuid.UUID
    description: str
    due_date: datetime | None = None
    priority: Priority = Priority.Medium


class TodoUpdate(BaseModel):
    description: str | None = None
    due_date: datetime | None = None
    priority: Priority | None = None
    is_completed: bool | None = None


class TodoRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    user_id: uuid.UUID
    description: str
    due_date: datetime | None
    is_completed: bool
    created_at: datetime
    completed_at: datetime | None
    priority: Priority
