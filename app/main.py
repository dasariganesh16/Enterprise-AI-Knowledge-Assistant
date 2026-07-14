
from fastapi import Depends
from sqlalchemy.orm import Session

from app.dependencies.database import get_db
from app.services.user_service import UserService
from contextlib import asynccontextmanager
from app.dependencies.ai import get_vector_store
from fastapi import FastAPI

from app.api.auth import router as auth_router
from app.db.init_db import init_db
from app.handlers.exception_handlers import (
    register_exception_handlers,
)
from app.api.document import router as document_router
from app.api import search
from app.api import chat


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()

    get_vector_store().load()

    yield


app = FastAPI(lifespan=lifespan)

register_exception_handlers(app)

@app.get("/")
def home():
    return {"message": "Enterprise AI Assistant is running"}


app.include_router(
    auth_router,
    prefix="/auth",
    tags=["Authentication"],
)

app.include_router(document_router)
app.include_router(search.router)
app.include_router(chat.router)