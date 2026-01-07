from fastapi import Depends, HTTPException, Header
from sqlalchemy.orm import Session

from src.app.routers.current_user import get_current_user
from src.app.databases import models
from src.app.databases.dependencies import get_db
from sqlalchemy import or_, select


def get_my_messages(
    authorization: str = Header(...),
    db: Session = Depends(get_db)
):
    token = authorization.replace("Bearer ", "")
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
