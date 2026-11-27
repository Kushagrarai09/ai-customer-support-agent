from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.routes import chat, health, tickets
from app.core.config import settings
from app.core.database import Base, engine
from app.models import Conversation, Message, Ticket  # noqa
Base.metadata.create_all(bind=engine)
app = FastAPI(title=settings.app_name, version="0.1.0")
origins = [x.strip() for x in settings.cors_origins.split(",") if x.strip()]
app.add_middleware(CORSMiddleware, allow_origins=origins, allow_credentials=True, allow_methods=["GET","POST","PATCH"], allow_headers=["Authorization","Content-Type"])
app.include_router(health.router)
app.include_router(chat.router, prefix="/api/v1")
app.include_router(tickets.router, prefix="/api/v1")
