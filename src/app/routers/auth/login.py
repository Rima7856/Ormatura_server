import logging

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

import jwt
from datetime import datetime, timedelta, UTC

from src.app.routers.auth.templates.schemas import UserResponseLogin
from src.app.schemas import UserCreate
from src.app.databases.models import User
from src.app.databases.dependencies import get_db
from src.app.routers.auth.hashing_pass import verify_password
from src.settings import settings

logger = logging.getLogger("ormatura")
logger.info('Router starting')

SECRET_KEY_FOR_TG_BOT, SECRET_KEY_FOR_TOKEN = settings.SECRET_KEY_FOR_TG_BOT, settings.SECRET_KEY_FOR_TOKEN

ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60


router = APIRouter()


def create_access_token(data: dict, expires_delta: timedelta | None = None):
    to_encode = data.copy()
    expire = datetime.now(UTC) + (expires_delta or timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES))
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY_FOR_TOKEN, algorithm=ALGORITHM)


@router.post("/login", response_model=UserResponseLogin)
async def login(user: UserCreate, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(User).where(User.username == user.username))
    db_user = result.scalar_one_or_none()
    if not db_user or not await verify_password(user.password, db_user.hashed_password):
        raise HTTPException(status_code=401, detail="Неверный логин или пароль")
    token = create_access_token({"sub": db_user.id})
    return {"access_token": token, "token_type": "bearer"}
