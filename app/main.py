import asyncio  # noqa: F401
from contextlib import asynccontextmanager
from typing import Annotated

from fastapi import Depends, FastAPI, Header, HTTPException
from scalar_fastapi import get_scalar_api_reference
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app import models
from app.database import engine, sessionLocal
from app.messages import TRANSLATIONS
from app.schemas import Status, TicketCreate, TicketUpdateStatus


@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(models.Base.metadata.create_all)
    yield
    await engine.dispose()


app = FastAPI(lifespan=lifespan)


async def get_db():
    async with sessionLocal() as db:
        try:
            yield db
        finally:
            db.close()


DbSession = Annotated[AsyncSession, Depends(get_db)]


async def get_lang(accept_language: str = Header("en")):
    if accept_language and accept_language.lower().startswith("ar"):
        return "ar"

    return "en"


@app.get("/")
async def welcome(lang: str = Depends(get_lang)):
    return {"message": TRANSLATIONS[lang]["welcome"]}


@app.get("/tickets")
async def get_all_tickets(db: DbSession,  status: Status | None = None):
    query = select(models.Ticket)
    if status:
        query = query.where(models.Ticket.status == status)
        
    result = await db.execute(query)
    return result.scalars().all()


@app.get("/tickets/{ticket_id}")
async def get_ticket_by_id(ticket_id: int, db: DbSession, lang: str = Depends(get_lang)):

    # ticket = db.query(models.Ticket).filter(ticket_id == models.Ticket.id).first()
    ticket =await db.get(models.Ticket, ticket_id)
    if not ticket:
        raise HTTPException(status_code=404, detail=TRANSLATIONS[lang]["not_found"])
    return ticket


@app.post("/tickets", status_code=201)
async def create_ticket(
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

    await db.commit()

    await db.refresh(new_ticket)
    return {"message": TRANSLATIONS[lang]["success_create"], "data": new_ticket}


@app.patch("/tickets/{ticket_id}")
async def update_ticket(
    ticket_id: int,
    ticket_status: TicketUpdateStatus,
    db:DbSession,
    lang: str = Depends(get_lang),
):
    ticket = await db.get(models.Ticket, ticket_id)

    if not ticket:
        raise HTTPException(status_code=404, detail=TRANSLATIONS[lang]["not_found"])

    ticket.status = ticket_status.status

    await db.commit()
    return ticket


@app.delete("/tickets/{ticket_id}")
async def delet_ticket(ticket_id: int, db: DbSession, lang: str = Depends(get_lang)):
    ticket = db.get(models.Ticket, ticket_id)

    if not ticket:
        raise HTTPException(status_code=404, detail=TRANSLATIONS[lang]["not_found"])

    await db.delete(ticket)

    await db.commit()
    return f"{TRANSLATIONS[lang]['delete']} ({TRANSLATIONS[lang]['id']}: {ticket_id})"



#test async
# @app.get("/test-async")
# async def test_async():
#     await asyncio.sleep(5)  # يحاكي عملية بطيئة تستغرق 5 ثوانٍ دون تجميد السيرفر
#     return {"message": "انتهت العملية البطيئة بعد 5 ثوانٍ!"}


@app.get("/scalar")
def get_scalar_decs():
    return get_scalar_api_reference(
        openapi_url=app.openapi_url,
        title="scalar api",
    )
