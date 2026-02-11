import logging
# from typing import Dict

from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session
# from jose import jwt, JWTError

from src.app.routers.chats.templates.schemas import ChatsResponse
from src.app.databases.dependencies import get_db
from src.app.routers.jwt.user import get_current_user
from sqlalchemy import or_
from src.app.databases.models import Message, User


logger = logging.getLogger("ormatura")
logger.info('Router starting')
router = APIRouter()
security = HTTPBearer()


def get_username_by_id(db, user_id: str):
    user = db.query(User).filter(User.id == user_id).first()
    return user.username if user else None


def get_user_dialogs(db, user_id):
    dialogs = (
        db.query(Message)
        .filter(
            or_(Message.sender_id == user_id,
                Message.receiver_id == user_id)
        )  # фильрация всех пользователей(с которыми он общался) по времени последнего использования
        .order_by(Message.timestamp.desc())
        .all()
    )
    # получаем уникальных собеседников
    interlocutors = {}  # id - username

    for msg in dialogs:
        # если пользователь отправитель
        if msg.sender_id == user_id:
            partner_id = msg.receiver_id
        else:
            partner_id = msg.sender_id

        # добавляем собеседника
        interlocutors[partner_id] = get_username_by_id(db, partner_id) or "Unknown"

    return interlocutors


@router.get("/", response_model=ChatsResponse)
def chats_endpoint(credentials: HTTPAuthorizationCredentials = Depends(security),
                   db: Session = Depends(get_db)):
    user = get_current_user(credentials, db)

    if not user:
        raise HTTPException(status_code=401, detail="Invalid token")

    dialogs = get_user_dialogs(db, user.id)

    # конвертируем словарь в список объектов, приводим id к строке
    return {"data": [{"id": str(uid), "username": uname} for uid, uname in dialogs.items()]}
