from fastapi import Depends, HTTPException, APIRouter  # , Header
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session

from src.app.routers.messages.templates.schemas import MessageResponse
from src.app.routers.jwt.user import get_current_user
from src.app.databases import models
from src.app.databases.dependencies import get_db


router = APIRouter(prefix="/delete")
security = HTTPBearer()


@router.delete("/{message_id}", response_model=MessageResponse)
def delete_message(
    message_id: str,
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: Session = Depends(get_db)
):
    user = get_current_user(credentials, db)

    if not user:
        raise HTTPException(status_code=401, detail="Invalid token")

    msg = db.get(models.Message, message_id)

    if not msg:
        raise HTTPException(status_code=404, detail="Message not found")

    if msg.sender_id != user.id and msg.receiver_id != user.id:
        raise HTTPException(status_code=403, detail="Not allowed to delete this message")

    db.delete(msg)
    db.commit()

    return msg
