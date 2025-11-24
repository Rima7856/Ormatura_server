from databases.database import SessionLocal
from databases.models import User
from .hashing_pass import pwd_context
from datetime import datetime
from zoneinfo import ZoneInfo
from .create_id import create_id_f


"""Возвращает: (успех, сообщение, данные)"""
def register_user(db: SessionLocal, user_id_tg_bot: int, username: str, password: str) -> tuple[bool, str, any]:
    try:

        # print(f"🔍 Получены данные для регистрации:")
        # print(f"   Telegram ID: {user_id_tg_bot}")
        # print(f"   Username: {username}")
        # print(f"   Password: {'*' * len(password)}")

        # Проверяем уникальность Telegram ID
        existing_tg_user = db.query(User).filter(User.user_id_tg_bot == user_id_tg_bot).first()

        if existing_tg_user:
            return False, "Пользователь с таким Telegram ID уже существует", None

        # Проверяем уникальность username
        existing_username = db.query(User).filter(User.username == username).first()
        if existing_username:
            return False, "Этот username уже занят", None
        id_messenger = create_id_f()
        # Хешируем пароль
        hashed_password = pwd_context.hash(password)
        print("✅ Пароль захэширован")
        created_at = datetime.now(ZoneInfo("Europe/Moscow"))
        # Создаем пользователя
        db_user = User(
            user_id_tg_bot=user_id_tg_bot,
            username=username,
            hashed_password=hashed_password,
            created_at=created_at,
            id=id_messenger
        )

        print("✅ Создан объект пользователя")

        db.add(db_user)
        db.commit()
        print("✅ Пользователь сохранен в БД")

        db.refresh(db_user)
        print(f"✅ Пользователь создан с ID: {db_user.id}")

        return True, "Регистрация успешна", db_user

    except Exception as e:
        print(f"❌ ОШИБКА при регистрации: {str(e)}")
        print(f"❌ Тип ошибки: {type(e)}")
        db.rollback()
        return False, f"Внутренняя ошибка сервера: {str(e)}", None
    # finally:
    #     db.close()

