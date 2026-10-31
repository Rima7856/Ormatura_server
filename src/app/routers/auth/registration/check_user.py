from sqlalchemy.orm import Session
from sqlalchemy import func
import logging
from fastapi import HTTPException, Depends
from src.app.databases.dependencies import get_db

# from src.app.databases.database import SessionLocal
from src.app.databases.models import User
from src.app.routers.auth.hashing_pass import pwd_context
from src.app.routers.auth.templates.schemas import UserRegister
from src.app.schemas import NewUser

logger = logging.getLogger("ormatura")


def check_user(user: UserRegister, db: Session = Depends(get_db)) -> NewUser:
    phone_number, username, password = user.phone_number, user.username, user.password

    existing_phone_user = db.query(User).filter(User.phone_number == phone_number).first()
    if existing_phone_user:
        raise HTTPException(409,
                            "Пользователь с таким телефоном уже существует")

    existing_username = db.query(User).filter(func.lower(User.username) == username.lower()).first()
    if existing_username:
        raise HTTPException(409,
                            "Этот username уже занят")
    try:
        hashed_password = pwd_context.hash(password)
        logger.info("✅ Пароль захэширован")

        db_user = NewUser(
            phone_number=phone_number,
            username=username,
            hashed_password=hashed_password
        )

        return db_user

    except Exception as e:
        logger.error(f"❌ ОШИБКА при регистрации: {str(e)}")
        logger.error(f"❌ Тип ошибки: {type(e)}")
        db.rollback()
        raise HTTPException( 500,
                             f"Внутренняя ошибка сервера")
