from src.app.databases.database import SessionLocal
from src.app.databases.models import User
from zoneinfo import ZoneInfo
import logging

logger = logging.getLogger("ormatura")


def get_all_users():
    """Получить всех пользователей"""
    db = SessionLocal()
    try:
        users = db.query(User).all()
        logger.info(f"Получено {len(users)} пользователей из базы")
        return users
    except Exception:
        logger.exception("Ошибка при получении пользователей")
        raise
    finally:
        db.close()


# Использование
users = get_all_users()
for user in users:
    logger.info(
        f"ID: {user.id}, "
        f"Phone: {user.phone_number[:2] + len(user.phone_number[2:]) * '*'}, "
        f"Username: {user.username}, "
        f"Password hash length: {len(user.hashed_password)}, "
        f"Created (Moscow): {user.created_at.replace(tzinfo=ZoneInfo('UTC')).astimezone(ZoneInfo('Europe/Moscow'))}, "
        f"UTC: {user.created_at}"
    )
