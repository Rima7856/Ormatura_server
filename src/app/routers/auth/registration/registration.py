import logging

from fastapi import APIRouter, Depends, HTTPException, Header
from sqlalchemy.orm import Session
from sqlalchemy import func

from src.app.databases.dependencies import get_db
from src.app.databases.database import SessionLocal
from src.app.databases.models import User
from src.app.routers.auth.hashing_pass import pwd_context
from src.app.schemas import UserResponse
from src.app.routers.auth.templates.schemas import UserRegister
from src.settings import settings

# from datetime import datetime
# from databases.create_id import create_id_f

logger = logging.getLogger("ormatura")
router = APIRouter()
SECRET_KEY_FOR_TG_BOT, SECRET_KEY_FOR_TOKEN = settings.SECRET_KEY_FOR_TG_BOT, settings.SECRET_KEY_FOR_TOKEN


def register_user(db: SessionLocal, phone_number: str, username: str, password: str) -> tuple[int, str, any]:
    try:
        # Проверяет уникальность Telegram ID
        existing_phone_user = db.query(User).filter(User.phone_number == phone_number).first()

        if existing_phone_user:
            return 409, "Пользователь с таким телефоном уже существует", None

        existing_username = db.query(User).filter(
            func.lower(User.username) == username.lower()
        ).first()

        if existing_username:
            return 409, "Этот username уже занят", None
        # id_messenger = create_id_f()

        # Хеширует пароль
        hashed_password = pwd_context.hash(password)
        logger.info("✅ Пароль захэширован")
        # created_at = datetime.now(UTC)
        # Создает пользователя
        db_user = User(
            phone_number=phone_number,
            username=username,
            hashed_password=hashed_password
        )

        db.add(db_user)
        db.commit()

        db.refresh(db_user)
        logger.info(f"✅ Пользователь создан с ID: {db_user.id}")

        return 200, "Регистрация успешна", db_user

    except Exception as e:
        logger.error(f"❌ ОШИБКА при регистрации: {str(e)}")
        logger.error(f"❌ Тип ошибки: {type(e)}")
        db.rollback()
        return 400, f"Внутренняя ошибка сервера: {str(e)}", None
    # finally:
    #     db.close()


@router.post("/register", response_model=UserResponse)
def register(user: UserRegister,
             db: Session = Depends(get_db),
             secret_key: str = Header(None, alias="X-Secret-Key")
             ):

    if SECRET_KEY_FOR_TG_BOT != secret_key:
        raise HTTPException(status_code=403, detail='Forbideden')
    status_code, message_text, user_data = register_user(
        db,
        user.phone_number,
        user.username,
        user.password
    )

    if status_code == 200:
        return user_data
    else:
        raise HTTPException(status_code=status_code, detail=message_text)
