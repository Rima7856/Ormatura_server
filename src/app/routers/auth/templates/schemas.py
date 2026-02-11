from pydantic import BaseModel  # , Field, ConfigDict
from src.app.schemas import UserBase, PhoneStr


class UserResponseLogin(BaseModel):
    access_token: str
    token_type: str = "bearer"


class UserCreate(UserBase):
    password: str


class UserRegister(UserCreate):
    phone_number: PhoneStr
