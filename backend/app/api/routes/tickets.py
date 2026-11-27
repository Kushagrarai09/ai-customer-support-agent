from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.schemas.ticket import TicketCreate, TicketResponse, TicketUpdate
from app.services.tickets import TicketService

router = APIRouter(prefix="/tickets", tags=["tickets"])

@router.post("", response_model=TicketResponse, status_code=201)
def create_ticket(payload: TicketCreate, db: Session = Depends(get_db)) -> TicketResponse:
    return TicketService(db).create(payload)

@router.get("", response_model=list[TicketResponse])
def list_tickets(status: str | None = Query(default=None), db: Session = Depends(get_db)) -> list[TicketResponse]:
    return TicketService(db).list(status=status)

@router.patch("/{ticket_id}", response_model=TicketResponse)
def update_ticket(ticket_id: str, payload: TicketUpdate, db: Session = Depends(get_db)) -> TicketResponse:
    ticket = TicketService(db).update(ticket_id, payload)
    if ticket is None:
        raise HTTPException(status_code=404, detail="Ticket not found")
    return ticket
