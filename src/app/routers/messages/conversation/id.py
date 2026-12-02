import logging
import uuid

from fastapi.security import HTTPBearer
from fastapi import Depends, HTTPException, APIRouter  # , Header
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import or_, select

from src.app.databases import models
from src.app.databases.dependencies import get_db
from src.app.routers.jwt.last_seen import get_current_user_and_update_last_seen
from src.app.routers.messages.templates.schemas import MessageResponse


router = APIRouter()
security = HTTPBearer()
logger = logging.getLogger("ormatura")
logger.info('Endpoint starting')


async def get_conversation(other_user_id: uuid.UUID, user,db: AsyncSession
):
    other_user_id = str(other_user_id)
    if not user:
        raise HTTPException(status_code=401, detail="Invalid token")
    other_user = await db.get(models.User, other_user_id)
    if not other_user:
        raise HTTPException(status_code=404, detail="User not found")

    stmt = select(models.Message).where(
        or_(
            (models.Message.sender_id == user.id) & (models.Message.receiver_id == other_user_id),
            (models.Message.sender_id == other_user_id) & (models.Message.receiver_id == user.id)
        )
    ).order_by(models.Message.timestamp.asc())

    messages = await db.scalars(stmt)
    return messages.all()


@router.get("/{other_user_id}", response_model=dict[str, list[MessageResponse]])
async def conversation_endpoint(
    other_user_id: uuid.UUID,
    user=Depends(get_current_user_and_update_last_seen),
    db: AsyncSession = Depends(get_db)
):
    return {"data": await get_conversation(other_user_id, user, db)}
