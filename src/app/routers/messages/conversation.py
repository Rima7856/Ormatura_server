from fastapi import Depends, HTTPException, Header  # ,  APIRouter
from sqlalchemy.orm import Session

from src.app.databases import models
from src.app.databases.dependencies import get_db

from sqlalchemy import or_, select
from src.app.routers.current_user import get_current_user


def get_conversation(
        other_user_id: str,
        authorization: str = Header(...),
        db: Session = Depends(get_db)
):
    token = authorization.replace("Bearer ", "")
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
