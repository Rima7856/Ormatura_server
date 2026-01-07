import logging
from src.app.databases.database import SessionLocal
from src.app.databases.models import User
from src.app.routers.auth.hashing_pass import pwd_context
# from datetime import datetime
# from databases.create_id import create_id_f

logger = logging.getLogger("ormatura")

"""Возвращает: (успех, сообщение, данные)"""


def register_user(db: SessionLocal, phone_number: str, username: str, password: str) -> tuple[int, str, any]:
    try:
        # Проверяет уникальность Telegram ID
        existing_phone_user = db.query(User).filter(User.phone_number == phone_number).first()

        if existing_phone_user:
            return 409, "Пользователь с таким телефоном уже существует", None

        # Проверяет уникальность username
        existing_username = db.query(User).filter(User.username == username).first()
        if existing_username:
            return 409, "Этот username уже занят", None
        # id_messenger = create_id_f()

        # Хеширует пароль
        hashed_password = pwd_context.hash(password)
        logger.info("✅ Пароль захэширован")
        # created_at = datetime.utcnow()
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
