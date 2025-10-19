# app/main.py
from fastapi import FastAPI
from .database import Base, engine
from .routers import users, auth, messages

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Messenger API")

app.include_router(auth.router)
app.include_router(users.router)
app.include_router(messages.router)
