from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from src.app.routers.users.templates.schemas import UserInfoResponse
from src.app.databases.dependencies import get_db
from src.app.databases import models
from src.app.routers.users.user_list import logger


router = APIRouter()
logger.info('Endpoint starting')


@router.get('/username', response_model=UserInfoResponse)
async def get_user_by_username(
    username: str,
    db: AsyncSession = Depends(get_db)
):
    username = username.strip()
    if not username:
        raise HTTPException(status_code=400, detail="Username cannot be empty")

    result = await db.execute(
        select(models.User).where(models.User.username == username)
    )
    user = result.scalar_one_or_none()

    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    return {"user": user}
