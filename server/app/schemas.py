# app/schemas.py
from datetime import datetime
from pydantic import BaseModel


class UserBase(BaseModel):
    username: str

class UserCreate(UserBase):
    password: str

class UserRegister(UserCreate):
    user_id_tg_bot: int


class UserResponse(UserBase):
    id: str
    # user_id_tg_bot: int
    username: str
    created_at: datetime

    class Config:
        from_attributes = True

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
        from_attributes = True

class InterlocutorResponse(BaseModel):
    id: str
    username: str
