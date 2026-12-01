from sqlalchemy import Column, Integer, String

from app.database import Base


class Ticket(Base):
    __tablename__ = "tickets"
    id = Column(Integer, primary_key=True,index=True)
    user_name = Column(String, index=True)
    location = Column(String)
    title = Column(String)
    description = Column(String)
    status = Column(String)
