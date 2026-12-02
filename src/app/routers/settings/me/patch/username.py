import logging

from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import HTTPBearer
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.exc import IntegrityError

from src.app.schemas import UserBase  # , UsernameStr
# from src.app.routers.settings.templates.schemas import ChangeUsernameResponse
# from src.app.databases.models import User
from src.app.routers.jwt.last_seen import get_current_user_and_update_last_seen
from src.app.databases.dependencies import get_db

security = HTTPBearer()
logger = logging.getLogger("ormatura")
logger.info('Router starting')


router = APIRouter()


async def update_username(user, new_username: str, db: AsyncSession):
    if not user:
        return False, "Пользователь не найден"  # пользователь не найден
    user.username = new_username

    try:
        await db.commit()
        return True, new_username
    except IntegrityError:
        await db.rollback()
        return False, "Username уже существует"


@router.patch("/username", response_model=UserBase)
async def change_username(new_user: UserBase,
                    user=Depends(get_current_user_and_update_last_seen),
                    db: AsyncSession = Depends(get_db)):
    new_username = new_user.username

    status, error = await update_username(user, new_username, db)
    if not status:
        raise HTTPException(status_code=400, detail=error)

    return UserBase(username=new_username)
