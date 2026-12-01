from typing import Annotated

from fastapi import Depends, FastAPI, Header, HTTPException
from scalar_fastapi import get_scalar_api_reference
from sqlalchemy.orm import Session

from app import models
from app.database import engine, sessionLocal
from app.messages import TRANSLATIONS
from app.schemas import Status, TicketCreate, TicketUpdateStatus

app = FastAPI()


models.Base.metadata.create_all(bind=engine)


def get_db():
    db = sessionLocal()
    try:
        yield db
    finally:
        db.close()


DbSession = Annotated[Session, Depends(get_db)]


def get_lang(accept_language: str = Header("en")):
    if accept_language and accept_language.lower().startswith("ar"):
        return "ar"

    return "en"


@app.get("/")
def welcome(lang: str = Depends(get_lang)):
    return {"message": TRANSLATIONS[lang]["welcome"]}


@app.get("/tickets")
def get_all_tickets(db: DbSession):

    return db.query(models.Ticket).all()


@app.get("/tickets/{ticket_id}")
def get_ticket_by_id(ticket_id: int, db: DbSession, lang: str = Depends(get_lang)):

    # ticket = db.query(models.Ticket).filter(ticket_id == models.Ticket.id).first()
    ticket = db.get(models.Ticket, ticket_id)
    if not ticket:
        raise HTTPException(status_code=404, detail=TRANSLATIONS[lang]["not_found"])
    return ticket


@app.post("/tickets")
def create_ticket(
    ticket_data: TicketCreate, db: DbSession, lang: str = Depends(get_lang)
):

    new_ticket = models.Ticket(
        user_name=ticket_data.user_name,
        location=ticket_data.location,
        title=ticket_data.title,
        description=ticket_data.description,
        status=Status.PENDING
    )

    db.add(new_ticket)

    db.commit()

    db.refresh(new_ticket)
    return {"message": TRANSLATIONS[lang]["success_create"], "data": new_ticket}


@app.put("/tickets/{ticket_id}")
def update_ticket(
    ticket_id: int,
    ticket_status: TicketUpdateStatus,
    db:DbSession,
    lang: str = Depends(get_lang),
):
    ticket = db.get(models.Ticket, ticket_id)

    if not ticket:
        raise HTTPException(status_code=404, detail=TRANSLATIONS[lang]["not_found"])

    ticket.status = ticket_status.status

    db.commit()
    return ticket


@app.delete("/tickets/{ticket_id}")
def delet_ticket(ticket_id: int, db: DbSession, lang: str = Depends(get_lang)):
    ticket = db.get(models.Ticket, ticket_id)

    if not ticket:
        raise HTTPException(status_code=404, detail=TRANSLATIONS[lang]["not_found"])

    db.delete(ticket)

    db.commit()
    return f"{TRANSLATIONS[lang]['delete']} ({TRANSLATIONS[lang]['id']}: {ticket_id})"


@app.get("/scalar")
def get_scalar_decs():
    return get_scalar_api_reference(
        openapi_url=app.openapi_url,
        title="scalar api",
    )
