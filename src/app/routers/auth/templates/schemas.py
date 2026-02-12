from pydantic import BaseModel, Field  # , Field, ConfigDict
from src.app.schemas import UserBase, PhoneStr


class UserResponseLogin(BaseModel):
    access_token: str
    token_type: str = "bearer"


class UserCreate(UserBase):
    password: str = Field(..., min_length=1, max_length=100)


class UserRegister(UserCreate):
    phone_number: PhoneStr
