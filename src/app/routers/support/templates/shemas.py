from pydantic import BaseModel


class Support(BaseModel):
    user_id: int
    username: str
    user_first_ser_names: str
    text: str
