from datetime import datetime
from typing import Annotated  # , List

from pydantic import BaseModel, Field, ConfigDict


PhoneStr = Annotated[
    str,
    Field(pattern=r"^\+\d{10,15}$", min_length=11, max_length=16)
]


class UserBase(BaseModel):
    username: str


# class UserPhoneResponse(BaseModel):
#     phone_number: PhoneStr
#
#     model_config = ConfigDict(from_attributes=True)


class UserResponse(UserBase):
    id: str
    username: str
    created_at: datetime
    last_seen: datetime
    avatar_url: str | None
    model_config = ConfigDict(from_attributes=True)


class InterlocutorResponse(BaseModel):
    id: str
    username: str
