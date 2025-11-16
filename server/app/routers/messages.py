# app/routers/messages.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from jose import jwt, JWTError
from .. import schemas
from databases import models
from databases.dependencies import get_db
from ..routers.auth import SECRET_KEY, ALGORITHM
from sqlalchemy import or_, select

router = APIRouter(prefix="/messages", tags=["Messages"])


def get_current_user(token: str, db: Session):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username = payload.get("sub")
        if not username:
            return None

        # Используем современный синтаксис SQLAlchemy 2.x
        stmt = select(models.User).where(models.User.username == username)
        user = db.scalar(stmt)
        return user

    except JWTError:
        return None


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
def get_conversation(
        other_user_id: str,
        token: str,
        db: Session = Depends(get_db)
):
    user = get_current_user(token, db)
    if not user:
        raise HTTPException(status_code=401, detail="Invalid token")

    # Проверяем, существует ли другой пользователь
    other_user = db.get(models.User, other_user_id)
    if not other_user:
        raise HTTPException(status_code=404, detail="User not found")

    # Получаем сообщения только между текущим пользователем и другим пользователем
    stmt = select(models.Message).where(
        or_(
            (models.Message.sender_id == user.id) & (models.Message.receiver_id == other_user_id),
            (models.Message.sender_id == other_user_id) & (models.Message.receiver_id == user.id)
        )
    ).order_by(models.Message.timestamp.asc())

    messages = db.scalars(stmt).all()
    return messages


@router.get("/my", response_model=list[schemas.MessageResponse])
def get_my_messages(
        token: str,
        db: Session = Depends(get_db)
):
    user = get_current_user(token, db)
    if not user:
        raise HTTPException(status_code=401, detail="Invalid token")

    # Получаем все сообщения пользователя (и отправленные, и полученные)
    stmt = select(models.Message).where(
        or_(
            models.Message.sender_id == user.id,
            models.Message.receiver_id == user.id
        )
    ).order_by(models.Message.timestamp.asc())

    messages = db.scalars(stmt).all()
    return messages