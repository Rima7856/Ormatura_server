from passlib.context import CryptContext
from sqlalchemy.orm import Session
from src.app.databases.database import engine  # путь к твоему engine/SessionLocal
from src.app.databases.models import User  # путь к твоей модели User

USER_ID = "dcc742e9-803c-4f55-ae6e-08c2a0d8ed66"
NEW_PASSWORD = "password"

# Настройка PassLib (bcrypt или тот же алгоритм, что у тебя в проекте)
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
hashed_password = pwd_context.hash(NEW_PASSWORD)

# Создаем сессию
session: Session = engine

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