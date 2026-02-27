from datetime import datetime, UTC
from typing import Annotated  # , List

from pydantic import BaseModel, Field, ConfigDict, field_validator


PhoneStr = Annotated[
    str,
    Field(pattern=r"^\+\d{10,15}$", min_length=11, max_length=16)
]
UsernameStr = Annotated[
    str,
    Field(..., min_length=3, max_length=32, pattern=r"^[a-zA-Z0-9_]+$")
]
PasswordStr = Annotated[
    str,
    Field(..., min_length=3, max_length=32, pattern=r"^\S+$")]


class UserBase(BaseModel):
    username: UsernameStr


class UserCreate(UserBase):
    password: PasswordStr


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

    # Применяем лечение SQLite сразу ко всем полям даты
    @field_validator("created_at", "last_seen", mode="after")
    @classmethod
    def ensure_utc(cls, v: datetime) -> datetime:
        if v.tzinfo is None:
            return v.replace(tzinfo=UTC)
        return v
    model_config = ConfigDict(from_attributes=True)


class InterlocutorResponse(BaseModel):
    id: str
    username: str
