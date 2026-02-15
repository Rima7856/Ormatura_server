import logging
import uuid

from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from fastapi import Depends, HTTPException, APIRouter  # , Header
from sqlalchemy.orm import Session
from sqlalchemy import or_, select

from src.app.databases import models
from src.app.databases.dependencies import get_db
from src.app.routers.jwt.last_seen import get_current_user_and_update_last_seen
from src.app.routers.messages.templates.schemas import MessageResponse


router = APIRouter()
security = HTTPBearer()
logger = logging.getLogger("ormatura")
logger.info('Endpoint starting')


def get_conversation(
        other_user_id: uuid.UUID,
        user,
        db: Session = Depends(get_db)
):
    other_user_id = str(other_user_id)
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


@router.get("/{other_user_id}", response_model=dict[str, list[MessageResponse]])
def conversation_endpoint(
    other_user_id: uuid.UUID,
    user = Depends(get_current_user_and_update_last_seen),
    db: Session = Depends(get_db)
):
    return {"data": get_conversation(other_user_id, user, db)}
