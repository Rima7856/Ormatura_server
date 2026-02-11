from fastapi import Depends, HTTPException, APIRouter  # , Header
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session
from sqlalchemy import or_, select

from src.app.routers.messages.templates.schemas import MessageResponse
from src.app.routers.jwt.user import get_current_user
from src.app.databases import models
from src.app.databases.dependencies import get_db


router = APIRouter()
security = HTTPBearer()


def get_my_messages(
    credentials,
    db: Session = Depends(get_db)
):
    user = get_current_user(credentials, db)
    if not user:
        raise HTTPException(status_code=401, detail="Invalid token")

    # Получаем все сообщения пользователя (и отправленные, и полученные)
    stmt = select(models.Message).where(
        or_(
            models.Message.sender_id == user.id,
            models.Message.receiver_id == user.id
        )
    ).order_by(models.Message.timestamp.asc())

    return db.scalars(stmt).all()


@router.get("/my", response_model=dict[str, list[MessageResponse]])
def my_messages_endpoint(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: Session = Depends(get_db)
):

    return {"data": get_my_messages(credentials, db)}
