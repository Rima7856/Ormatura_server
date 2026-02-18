from pydantic import BaseModel
from typing import Annotated

class ChangePassword(BaseModel):
    old_password: Annotated[str, ]
    new_password: Annotated[str, ]


class ChangeUsername(BaseModel):
    username: Annotated[str, ]

