from fastapi import FastAPI
from .routers import auth, users, messages
from .database import Base, engine

# Создаём все таблицы
Base.metadata.create_all(bind=engine)

app = FastAPI()

# Подключаем роутеры
app.include_router(auth.router)
app.include_router(users.router)
app.include_router(messages.router)
