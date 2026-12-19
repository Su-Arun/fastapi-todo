import uuid

from fastapi import APIRouter, status

from app.database.core import DBSession
from app.schemas.user import UserCreate, UserLogin, UserRead, UserUpdate
from app.services import user as service

router = APIRouter(prefix="/users", tags=["users"])


@router.get("", response_model=list[UserRead])
def list_users(db: DBSession):
    return service.list_users(db)


@router.post("/login", response_model=UserRead)
def login(data: UserLogin, db: DBSession):
    return service.authenticate(db, data)


@router.get("/{user_id}", response_model=UserRead)
def get_user(user_id: uuid.UUID, db: DBSession):
    return service.get_user(db, user_id)


@router.post("", response_model=UserRead, status_code=status.HTTP_201_CREATED)
def create_user(data: UserCreate, db: DBSession):
    return service.create_user(db, data)


@router.put("/{user_id}", response_model=UserRead)
def update_user(user_id: uuid.UUID, data: UserUpdate, db: DBSession):
    return service.update_user(db, user_id, data)
