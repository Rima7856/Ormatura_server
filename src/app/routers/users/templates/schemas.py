from pydantic import BaseModel, ConfigDict  # , Field
from typing import List, Optional
from src.app.schemas import UserResponse  # , PhoneStr


class UserInDBbyPhone(BaseModel):
    user_in_db: bool
    id: Optional[str]

    model_config = ConfigDict(from_attributes=True)


class UserInfoResponse(BaseModel):
    user: UserResponse


class UserListResponse(BaseModel):
    data: List[UserResponse]
