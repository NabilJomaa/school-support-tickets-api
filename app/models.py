from typing import Annotated

from sqlalchemy import Column, Enum, Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base
from app.schemas import Status

ST = Annotated[Status, str]

class Ticket(Base):
    __tablename__ = "tickets"
    id = Column(Integer, primary_key=True,index=True)
    user_name = Column(String, index=True)
    location = Column(String)
    title = Column(String)
    description = Column(String)
    status: Mapped[Status] = mapped_column(
        Enum(Status, name="ticket_status_enum"),
        default=Status.PENDING,
        nullable=False
    )
