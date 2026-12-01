from enum import StrEnum

from pydantic import BaseModel, Field


class Status(StrEnum):
    PENDING = "PENDING"
    RESOLVED = "RESOLVED"


class TicketCreate(BaseModel):
    user_name: str = Field(max_length=13, min_length=3)
    location: str =  Field(max_length=13, min_length=3)
    title: str = Field(max_length=50, min_length=5)
    description: str = Field(max_length=75, min_length=5)


class TicketUpdateStatus(BaseModel):
    status: Status = Status.PENDING

