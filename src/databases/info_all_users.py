from src.databases.database import SessionLocal
from src.databases.models import User
from zoneinfo import ZoneInfo

def get_all_users():
    """Получить всех пользователей"""
    db = SessionLocal()
    try:
        users = db.query(User).all()
        return users
    finally:
        db.close()

# Использование
users = get_all_users()
for user in users:
    print(f"ID: {user.id}")
    print(f"Phone number: {user.phone_number[:2]+len(user.phone_number[2:])*'*'}")
    print(f"Username: {user.username}")
    print(f"Password Hash: {len(user.hashed_password)*'*'}")
    now_utc = user.created_at
    now_moscow = now_utc.replace(tzinfo=ZoneInfo("UTC")).astimezone(ZoneInfo("Europe/Moscow"))
    print(f"Created (Moscow): {now_moscow}, UTC: {now_utc}")
    print("-" * 30)