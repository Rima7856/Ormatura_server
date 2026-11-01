from fastapi import APIRouter, Header, HTTPException, status, Depends
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from src.app.routers.users.templates.schemas import UserInDBbyPhone
from src.app.schemas import PhoneStr
from src.app.databases.dependencies import get_db
from src.app.databases import models
from src.app.routers.users.user_list import logger
from src.settings import settings


router = APIRouter()
logger.info('Endpoint starting')
SECRET_KEY_FOR_TG_BOT = settings.SECRET_KEY_FOR_TG_BOT


@router.get('/user_in_db', response_model=UserInDBbyPhone)
async def user_in_db(
    db: AsyncSession = Depends(get_db),
    phone_number_user: str = Header(None, alias="X-Phone-Number"),
    secret_key: str = Header(None, alias="X-Secret-Key")
):
    if SECRET_KEY_FOR_TG_BOT != secret_key:
        raise HTTPException(status_code=403, detail='Forbidden')

    if not PhoneStr(phone_number_user):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid phone number format. Required format: begins with '+' and contains 10-15 digits."
        )

    result = await db.execute(
        select(models.User.id).where(
            models.User.phone_number == phone_number_user
        )
    )

    user_id = result.scalar_one_or_none()
    if_user_in_bd = user_id is not None

    return UserInDBbyPhone(
        user_in_db=if_user_in_bd,
        id=user_id
    )