from pydantic import BaseModel
from typing import List
from src.app.schemas import InterlocutorResponse


class ChatsResponse(BaseModel):
    data: List[InterlocutorResponse]
