from pydantic import BaseModel
from datetime import datetime

# --- User ---
class UserCreate(BaseModel):
    username: str
    password: str

class UserOut(BaseModel):
    id: int
    username: str
    created_at: datetime

    class Config:
        orm_mode = True

# --- Message ---
class MessageCreate(BaseModel):
    text: str

class MessageOut(BaseModel):
    id: int
    text: str
    sender_id: int
    created_at: datetime

    class Config:
        orm_mode = True
