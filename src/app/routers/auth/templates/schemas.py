from pydantic import BaseModel  # , Field  , Field, ConfigDict
from src.app.schemas import UserCreate, PhoneStr


class UserResponseLogin(BaseModel):
    access_token: str
    token_type: str = "bearer"


class UserRegister(UserCreate):
    phone_number: PhoneStr
