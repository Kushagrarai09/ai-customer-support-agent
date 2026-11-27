from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes import chat, health, tickets
from app.core.config import settings
from app.core.database import Base, engine
from app.models import Conversation, Message, Ticket  # noqa: F401 - register models

Base.metadata.create_all(bind=engine)

app = FastAPI(title=settings.app_name, description="Grounded AI customer support with human escalation.", version="0.1.0")
origins = [origin.strip() for origin in settings.cors_origins.split(",") if origin.strip()]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins or ["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["GET", "POST", "PATCH"],
    allow_headers=["Authorization", "Content-Type"],
)
app.include_router(health.router)
app.include_router(chat.router, prefix="/api/v1")
app.include_router(tickets.router, prefix="/api/v1")
