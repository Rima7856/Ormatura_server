import logging

from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import HTTPBearer
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.exc import IntegrityError

from src.app.routers.settings.templates.schemas import ChangePassword
# from src.app.databases.models import User
from src.app.routers.auth.hashing_pass import hash_password, verify_password
from src.app.routers.jwt.last_seen import get_current_user_and_update_last_seen
from src.app.databases.dependencies import get_db


security = HTTPBearer()
logger = logging.getLogger("ormatura")
logger.info('Router starting')


router = APIRouter()


async def update_password(user, new_password: str, db: AsyncSession = Depends(get_db)):
    if not user:
        return False, "Пользователь не найден"

    hashed_password = await hash_password(new_password)
    user.hashed_password = hashed_password

    try:
        await db.commit()
        return True, 'Пароль захэширован'

    except IntegrityError as e:
        return False, e


@router.patch("/password", response_model=dict[str, str])
async def change_password(new_user: ChangePassword,
                    user=Depends(get_current_user_and_update_last_seen),
                    db: AsyncSession = Depends(get_db)):

    old_password = new_user.old_password.strip()
    new_password = new_user.new_password.strip()

    if not await verify_password(old_password, user.hashed_password):
        raise HTTPException(
            status_code=401,
            detail="Неверный старый пароль"
        )

    status, error = await update_password(user, new_password, db)

    if not status:
        raise HTTPException(status_code=400, detail=error)

    return {'data': error}
