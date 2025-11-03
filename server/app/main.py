# app/main.py
from fastapi import FastAPI
from general.create_tables import create_tables
from .routers import users, auth, messages

create_tables()

app = FastAPI(title="Messenger API")

app.include_router(auth.router)
app.include_router(users.router)
app.include_router(messages.router)
