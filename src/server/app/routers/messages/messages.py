# app/routers/messages.py
import logging

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from src.server.app import schemas
from src.databases import models
from src.databases.dependencies import get_db

from src.server.app.routers.current_user import get_current_user

from src.server.app.routers.messages.my_messages import get_my_messages
from src.server.app.routers.messages.conversatinon import get_conversation

router = APIRouter(prefix="/messages", tags=["Messages"])

logger = logging.getLogger("ormatura")
logger.info('Router starting')


@router.post("/", response_model=schemas.MessageResponse)
def send_message(
        message: schemas.MessageCreate,
        token: str,
        db: Session = Depends(get_db)
):
    user = get_current_user(token, db)
    if not user:
        raise HTTPException(status_code=401, detail="Invalid token")

    # Проверяем, существует ли получатель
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


@router.get("/conversation/{other_user_id}", response_model=list[schemas.MessageResponse])
def conversation_endpoint(
        other_user_id: str,
        token: str,
        db: Session = Depends(get_db)
):
    return get_conversation(other_user_id, token, db)


@router.get("/my", response_model=list[schemas.MessageResponse])
async def my_messages_endpoint(token: str,
                               db: Session = Depends(get_db)):
    return get_my_messages(token, db)
