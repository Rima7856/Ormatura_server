# app/schemas.py
from datetime import datetime
from pydantic import BaseModel


class UserBase(BaseModel):
    user_id_tg_bot: int
    username: str


class UserCreate(UserBase):
    password: str


class UserResponse(UserBase):
    id: str

    class Config:
        orm_mode = True

class UserLogin(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: UserResponse

class MessageBase(BaseModel):
    content: str


class MessageCreate(MessageBase):
    receiver_id: str


class MessageResponse(MessageBase):
    id: str
    sender_id: str
    receiver_id: str
    timestamp: datetime

    class Config:
        orm_mode = True
