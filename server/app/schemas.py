# app/schemas.py
from datetime import datetime
from pydantic import BaseModel, constr

PhoneStr = constr(
    min_length=12,
    max_length=12)

class UserBase(BaseModel):
    username: str

class UserCreate(UserBase):
    password: str

class UserRegister(UserCreate):
    phone_number:  PhoneStr
class UserPhoneSchema(BaseModel):
    phone_number: PhoneStr

    class Config:
        orm_mode = True

class UserResponse(UserBase):
    id: str
    # phone_number: PhoneStr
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
