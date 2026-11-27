from datetime import datetime
from typing import Literal
from pydantic import BaseModel, Field

class TicketCreate(BaseModel):
    subject: str = Field(min_length=3, max_length=200)
    description: str = Field(min_length=5, max_length=5000)
    customer_email: str = Field(min_length=5, max_length=255)
    priority: Literal["low", "normal", "high", "urgent"] = "normal"

class TicketUpdate(BaseModel):
    status: Literal["open", "in_progress", "resolved", "closed"]

class TicketResponse(BaseModel):
    id: str
    subject: str
    description: str
    customer_email: str
    priority: str
    status: str
    created_at: datetime
    model_config = {"from_attributes": True}
