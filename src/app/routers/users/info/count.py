from fastapi import APIRouter, Depends
from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from src.app.databases.dependencies import get_db
from src.app.databases import models
from src.app.routers.users.user_list import logger


router = APIRouter()
logger.info('Endpoint starting')


@router.get('/count', response_model=dict[str, int])
async def get_count_users(db: AsyncSession = Depends(get_db)):
    result = await db.execute(
        select(func.count()).select_from(models.User)
    )
    return {'count_users': result.scalar_one()}
