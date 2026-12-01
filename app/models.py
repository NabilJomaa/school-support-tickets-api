from typing import Annotated

from sqlalchemy import Column, Enum, Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base
from app.schemas import Status


class Ticket(Base):
    __tablename__ = "tickets"
    id = Column(Integer, primary_key=True,index=True)
    user_name = Column(String, index=True)
    location = Column(String)
    title = Column(String)
    description = Column(String)
    status= Column(String)
