# app/main.py
from fastapi import FastAPI
from databases.create_tables import create_tables
from .routers import users, auth, chats
from server.app.routers.messages import messages

create_tables()

app = FastAPI(title="Messenger API")

app.include_router(auth.router)
app.include_router(users.router)
app.include_router(messages.router)
app.include_router(chats.router)