from datetime import datetime, UTC
from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession
from src.app.databases.models import User
from src.app.databases.dependencies import get_db
from src.app.routers.jwt.user import get_current_user


async def get_current_user_and_update_last_seen(
        current_user: User = Depends(get_current_user),
        db: AsyncSession = Depends(get_db)
):
    # Если get_current_user не найдет юзера, она сама выбросит 401,
    # так что здесь мы уверены, что юзер есть.

    current_user.last_seen = datetime.now(UTC)
    await db.commit()
    # db.refresh(current_user) # опционально, если нужны свежие данные

    return current_user
