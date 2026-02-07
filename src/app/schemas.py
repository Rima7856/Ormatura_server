# app/schemas.py
from datetime import datetime
from typing import Annotated, List

from pydantic import BaseModel, Field, ConfigDict


PhoneStr = Annotated[
    str,
    Field(pattern=r"^\+\d{10,15}$", min_length=11, max_length=16)
]


class UserBase(BaseModel):
    username: str


class UserCreate(UserBase):
    password: str


class UserRegister(UserCreate):
    phone_number: PhoneStr


class UserPhoneResponse(BaseModel):
    phone_number: PhoneStr

    model_config = ConfigDict(from_attributes=True)


class UserResponse(UserBase):
    id: str
    username: str
    created_at: datetime
    last_seen: datetime
    avatar_url: str | None
    model_config = ConfigDict(from_attributes=True)


class UserResponseLogin(BaseModel):
    access_token: str
    token_type: str = "bearer"


class UserListResponse(BaseModel):
    data: List[UserResponse]


class UserInfoResponse(BaseModel):
    user: UserResponse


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

    model_config = ConfigDict(from_attributes=True)


class InterlocutorResponse(BaseModel):
    id: str
    username: str


class ChatsResponse(BaseModel):
    data: List[InterlocutorResponse]


class UserInDBbyPhone(BaseModel):
    user_in_db: bool

    model_config = ConfigDict(from_attributes=True)


class Support(BaseModel):
    user_id: int
    username: str
    user_first_ser_names: str
    text: str
