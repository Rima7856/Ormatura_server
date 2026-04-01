from src.app.routers.auth.hashing_pass import pwd_context
from sqlalchemy.orm import Session
from src.app.databases.database import SessionLocal    # путь к твоему engine/SessionLocal
from src.app.databases.models import User  # путь к твоей модели User

USER_ID = "cfcafcb9-1209-4e6a-a37d-8315a5b9ecbe"
NEW_PASSWORD = "RjzzfjRrzT2ed"

# Настройка PassLib (bcrypt или тот же алгоритм, что у тебя в проекте)
hashed_password = pwd_context.hash(NEW_PASSWORD)

# Создаем сессию
session: Session = SessionLocal()

try:
    user = session.query(User).filter(User.id == USER_ID).first()
    if not user:
        print(f"Пользователь с id {USER_ID} не найден")
    else:
        user.hashed_password = hashed_password
        session.commit()
        print(f"Пароль для пользователя {user.username} успешно изменён")
finally:
    session.close()
