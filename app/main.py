from contextlib import asynccontextmanager

from fastapi import FastAPI
from slowapi import _rate_limit_exceeded_handler
from slowapi.errors import RateLimitExceeded

from app.api.routers import todos, users
from app.core.config import settings
from app.core.logging import configure_logging
from app.core.rate_limiting import limiter
from app.database.core import Base, engine
from app.entities import todo, user  # noqa: F401  (register models)

configure_logging(settings.log_level)


@asynccontextmanager
async def lifespan(_: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(title=settings.app_name, lifespan=lifespan)
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

app.include_router(users.router)
app.include_router(todos.router)


@app.get("/health", tags=["health"])
def health():
    return {"status": "ok"}
