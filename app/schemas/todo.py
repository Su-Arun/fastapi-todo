import uuid
from datetime import datetime

from typing import Annotated

from pydantic import BaseModel, BeforeValidator, ConfigDict, PlainSerializer

from app.entities.todo import Priority


def _priority_from_name(value):
    if isinstance(value, str) and value in Priority.__members__:
        return Priority[value]
    return value


# Accept/return priority by name ("High"); numeric values are still accepted on input.
PriorityField = Annotated[
    Priority,
    BeforeValidator(_priority_from_name),
    PlainSerializer(lambda p: p.name, return_type=str),
]


class TodoCreate(BaseModel):
    user_id: uuid.UUID
    description: str
    due_date: datetime | None = None
    priority: PriorityField = Priority.Medium


class TodoUpdate(BaseModel):
    description: str | None = None
    due_date: datetime | None = None
    priority: PriorityField | None = None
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
    priority: PriorityField
