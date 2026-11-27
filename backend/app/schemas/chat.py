from datetime import datetime
from pydantic import BaseModel, Field

class ChatRequest(BaseModel):
    message: str = Field(min_length=2, max_length=4000)
    conversation_id: str | None = None
    customer_email: str | None = Field(default=None, max_length=255)

class SourceReference(BaseModel):
    article_id: str
    title: str
    score: int

class ChatResponse(BaseModel):
    conversation_id: str
    answer: str
    escalated: bool
    escalation_reason: str | None = None
    sources: list[SourceReference] = Field(default_factory=list)

class MessageResponse(BaseModel):
    role: str
    content: str
    created_at: datetime

class ConversationResponse(BaseModel):
    conversation_id: str
    customer_email: str | None
    messages: list[MessageResponse]
