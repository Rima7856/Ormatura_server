import logging
from typing import Any

from fastapi import APIRouter, Depends, HTTPException, Header
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import func, select

from src.app.databases.dependencies import get_db
from src.app.databases.models import User
from src.app.routers.auth.hashing_pass import hash_password
from src.app.schemas import UserResponse
from src.app.routers.auth.templates.schemas import UserRegister
from src.settings import settings

# from datetime import datetime
# from databases.create_id import create_id_f

logger = logging.getLogger("ormatura")
router = APIRouter()
SECRET_KEY_FOR_TG_BOT, SECRET_KEY_FOR_TOKEN = settings.SECRET_KEY_FOR_TG_BOT, settings.SECRET_KEY_FOR_TOKEN


async def register_user(db: AsyncSession, phone_number: str,
                        username: str, password: str) -> tuple[int, str, Any]:

    try:
        existing_phone_user = await db.execute(select(User).where(User.phone_number == phone_number))

        if existing_phone_user.scalar_one_or_none():
            return 409, "Пользователь с таким телефоном уже существует", None

        existing_username = await db.execute(
            select(User).where(
                func.lower(User.username) == username.lower()
            )
        )

        if existing_username.scalar_one_or_none():
            return 409, "Этот username уже занят", None

        hashed_password = await hash_password(password)
        logger.info("✅ Пароль захэширован")
        # created_at = datetime.now(UTC)

        # Создает пользователя
        db_user = User(
            phone_number=phone_number,
            username=username,
            hashed_password=hashed_password
        )

        db.add(db_user)
        await db.commit()

        await db.refresh(db_user)
        logger.info(f"✅ Пользователь создан с ID: {db_user.id}")

        return 200, "Регистрация успешна", db_user

    except IntegrityError:
        await db.rollback()
        logger.warning("Конфликт уникальности при регистрации")
        return 409, "Пользователь с такими данными уже существует", None

    except Exception as e:
        await db.rollback()
        logger.exception(f"❌ ОШИБКА при регистрации: {str(e)}")
        logger.exception(f"❌ Тип ошибки: {type(e)}")
        return 500, "Внутренняя ошибка сервера", None


@router.post("/register", response_model=UserResponse)
async def register(
        user: UserRegister,
        db: AsyncSession = Depends(get_db),
        secret_key: str = Header(None, alias="X-Secret-Key")
):

    if SECRET_KEY_FOR_TG_BOT != secret_key:
        raise HTTPException(status_code=403, detail='Forbidden')
    status_code, message_text, user_data = await register_user(
        db,
        user.phone_number,
        user.username,
        user.password
    )

    if status_code == 200:
        return user_data

    raise HTTPException(status_code=status_code, detail=message_text)
