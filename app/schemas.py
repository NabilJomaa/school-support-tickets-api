from enum import StrEnum

from pydantic import BaseModel, Field


class Status(StrEnum):
    PENDING = "PENDING"
    RESOLVED = "RESOLVED"

class TicketUpdateStatus(BaseModel):
    status: Status 

class TicketCreate(BaseModel):
    user_name: str = Field(min_length=3, max_length=50, examples=["Ahmad Ali"])
    location: str = Field(min_length=3, max_length=50, examples=["Computer Lab 2"])
    title: str = Field(min_length=5, max_length=100, examples=["Projector not working"])
    description: str = Field(min_length=5, max_length=500, examples=["The HDMI cable is disconnected or damaged."])



