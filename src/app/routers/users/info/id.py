from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from src.app.routers.users.templates.schemas import UserInfoResponse
from src.app.databases.dependencies import get_db
from src.app.databases import models
from src.app.routers.users.user_list import logger


router = APIRouter()
logger.info('Endpoint starting')


@router.get('/id', response_model=UserInfoResponse)
async def get_user_by_id(user_id: str, db: AsyncSession = Depends(get_db)):
    user = await db.get(models.User, user_id)

    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    return {"user": user}
