from pydantic import BaseModel
from src.app.schemas import UsernameStr, PasswordStr
# from typing import Annotated


class ChangePassword(BaseModel):
    password: PasswordStr


# class ChangeUsernameResponse(BaseModel):
#     username: UsernameStr
