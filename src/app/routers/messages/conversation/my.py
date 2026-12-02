from fastapi import Depends, HTTPException, APIRouter  # , Header
from fastapi.security import HTTPBearer
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import or_, select

from src.app.routers.messages.templates.schemas import MessageResponse
from src.app.routers.jwt.last_seen import get_current_user_and_update_last_seen
from src.app.databases import models
from src.app.databases.dependencies import get_db

router = APIRouter()
security = HTTPBearer()


async def get_my_messages(user, db: AsyncSession):
    if not user:
        raise HTTPException(status_code=401, detail="Invalid token")
    stmt = select(models.Message).where(
        or_(
            models.Message.sender_id == user.id,
            models.Message.receiver_id == user.id
        )
    ).order_by(models.Message.timestamp.asc())

    results = await db.scalars(stmt)
    return results.all()


@router.get("/my", response_model=dict[str, list[MessageResponse]])
async def my_messages_endpoint(
    user=Depends(get_current_user_and_update_last_seen),
    db: AsyncSession = Depends(get_db)
):

    return {"data": await get_my_messages(user, db)}
