from pydantic import BaseModel, Field, ConfigDict, field_validator
from datetime import datetime, UTC


class MessageBase(BaseModel):
    content: str = Field(..., min_length=1, max_length=500)


class MessageCreate(MessageBase):
    receiver_id: str


class MessageResponse(MessageBase):
    id: str
    sender_id: str
    receiver_id: str
    timestamp: datetime

    @field_validator("timestamp", mode="after")
    @classmethod
    def ensure_utc(cls, v: datetime) -> datetime:
        # Если часовой пояс потерялся при чтении из SQLite, добавляем его
        if v.tzinfo is None:
            return v.replace(tzinfo=UTC)
        return v


    model_config = ConfigDict(from_attributes=True)
