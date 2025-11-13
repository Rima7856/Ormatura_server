from databases.database import SessionLocal
from databases.models import User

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
    print(f"Telegram ID: {user.user_id_tg_bot}")
    print(f"Username: {user.username}")
    print(f"Password Hash: {user.hashed_password}")
    print(f"Created: {user.created_at}")
    print("-" * 30)