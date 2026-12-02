import logging
# from typing import Dict

from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import HTTPBearer
# from jose import jwt, JWTError

from src.app.routers.chats.templates.schemas import ChatsResponse
from src.app.databases.dependencies import get_db
from src.app.routers.jwt.last_seen import get_current_user_and_update_last_seen
from sqlalchemy import case, func, or_, select
from sqlalchemy.ext.asyncio import AsyncSession
from src.app.databases.models import Message, User


logger = logging.getLogger("ormatura")
logger.info('Router starting')
router = APIRouter()
security = HTTPBearer()


# def get_username_by_id(db, user_id: str):
#     user = db.query(User).filter(User.id == user_id).first()
#     return user.username if user else None


async def get_user_dialogs(db: AsyncSession, user_id: str):
    partner_id = case((Message.sender_id == user_id, Message.receiver_id), else_=Message.sender_id)
    stmt = (
        select(User.id, User.username)
        .select_from(Message)
        .join(User, User.id == partner_id)
        .where(or_(Message.sender_id == user_id, Message.receiver_id == user_id))
        .group_by(User.id, User.username)
        .order_by(func.max(Message.timestamp).desc().nulls_last())
    )
    result = await db.execute(stmt)
    return [{"id": str(i), "username": u} for i, u in result.all()]


@router.get("/", response_model=ChatsResponse)
@router.get("/", response_model=ChatsResponse)
async def chats_endpoint(user=Depends(get_current_user_and_update_last_seen),
                         db: AsyncSession = Depends(get_db)):
    return {"data": await get_user_dialogs(db, user.id)}