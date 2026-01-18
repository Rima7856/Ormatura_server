import logging

from fastapi import APIRouter, Depends, HTTPException  # , Header
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session

from src.app import schemas
from src.app.databases import models
from src.app.databases.dependencies import get_db

from src.app.routers.user import get_current_user

from src.app.routers.messages.my_messages import get_my_messages
from src.app.routers.messages.conversation import get_conversation

router = APIRouter(prefix="/messages", tags=["Messages"])

logger = logging.getLogger("ormatura")
logger.info('Router starting')
security = HTTPBearer()


@router.post("/", response_model=schemas.MessageResponse)
def send_message(
    message: schemas.MessageCreate,
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: Session = Depends(get_db)
):
    token = credentials.credentials

    user = get_current_user(token, db)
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
    return msg


@router.get("/conversation/{other_user_id}", response_model=dict[str, list[schemas.MessageResponse]])
def conversation_endpoint(
    other_user_id: str,
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: Session = Depends(get_db)
):
    token = credentials.credentials
    return {"data": get_conversation(other_user_id, token, db)}


@router.get("/my", response_model=dict[str, list[schemas.MessageResponse]])
def my_messages_endpoint(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: Session = Depends(get_db)
):
    token = credentials.credentials
    return {"data": get_my_messages(token, db)}
