from databases.database import SessionLocal
from databases.models import User
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["sha256_crypt"], deprecated="auto")



"""Возвращает: (успех, сообщение, данные)"""
def register_user(user_id: int, username: str, password: str) -> tuple[bool, str, any]:

    db = SessionLocal()
    try:
        # print(f"🔍 Получены данные для регистрации:")
        # print(f"   Telegram ID: {user_id}")
        # print(f"   Username: {username}")
        # print(f"   Password: {'*' * len(password)}")

        # Проверяем уникальность Telegram ID
        existing_tg_user = db.query(User).filter(User.user_id_tg_bot == user_id).first()

        if existing_tg_user:
            return False, "Пользователь с таким Telegram ID уже существует", None

        # Проверяем уникальность username
        existing_username = db.query(User).filter(User.username == username).first()
        if existing_username:
            return False, "Этот username уже занят", None

        # Хешируем пароль
        hashed_password = pwd_context.hash(password)
        print("✅ Пароль захэширован")

        # Создаем пользователя
        db_user = User(
            user_id_tg_bot=user_id,
            username=username,
            hashed_password=hashed_password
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
    finally:
        db.close()