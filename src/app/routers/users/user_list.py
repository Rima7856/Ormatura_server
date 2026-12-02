import logging

from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from src.app.routers.users.templates.schemas import UserListResponse
from src.app.databases import models
from src.app.databases.dependencies import get_db


logger = logging.getLogger("ormatura")
logger.info('Router starting')


router = APIRouter()


@router.get("/", response_model=UserListResponse)
async def get_users(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(models.User))
    users = result.scalars().all()

    return {'data': users}