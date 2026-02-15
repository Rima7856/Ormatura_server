import logging
# import datetime
from fastapi import APIRouter, Depends, HTTPException  # , Header
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session

from src.app.routers.jwt.last_seen import get_current_user_and_update_last_seen
from src.app.routers.messages.templates.schemas import MessageResponse, MessageCreate
from src.app.databases import models
from src.app.databases.dependencies import get_db

from src.app.routers.jwt.user import get_current_user

# from src.app.routers.messages.my import get_my_messages
# from src.app.routers.messages.conversation import get_conversation

router = APIRouter()

logger = logging.getLogger("ormatura")
logger.info('Router starting')
security = HTTPBearer()


@router.post("/", response_model=MessageResponse)
def send_message(
    message: MessageCreate,
    user = Depends(get_current_user_and_update_last_seen),
    db: Session = Depends(get_db)
):
    if not user:
        raise HTTPException(status_code=401, detail="Invalid token")

    receiver = db.get(models.User, message.receiver_id)
    if not receiver:
        raise HTTPException(status_code=404, detail="Receiver not found")

    msg = models.Message(
        content=message.content,
        sender_id=user.id,
        receiver_id=message.receiver_id
    )
    db.add(msg)
    db.commit()
    db.refresh(msg)
    # msg.timestamp = msg.timestamp.replace(tzinfo=datetime.UTC)
    return msg
