from pydantic import BaseModel
from src.app.schemas import PasswordStr  # , UsernameStr
# from typing import Annotated


class ChangePassword(BaseModel):
    old_password: PasswordStr
    new_password: PasswordStr


# class ChangeUsernameResponse(BaseModel):
#     username: UsernameStr
