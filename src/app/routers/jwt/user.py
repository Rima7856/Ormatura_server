from sqlalchemy.orm import Session
from jose import jwt, JWTError
from sqlalchemy import select
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from fastapi import Depends, HTTPException, status

import logging
from src.app.routers.auth.auth_server import SECRET_KEY_FOR_TOKEN, ALGORITHM
from src.app.databases import models
from src.app.databases.dependencies import get_db


security = HTTPBearer()
logger = logging.getLogger("ormatura")


def get_current_user(
        credentials: HTTPAuthorizationCredentials = Depends(security),
        db: Session = Depends(get_db)
):
    token = credentials.credentials  # Извлекаем токен из "Bearer <token>"

    try:
        payload = jwt.decode(token, SECRET_KEY_FOR_TOKEN, algorithms=[ALGORITHM])
        username = payload.get("sub")

        if not username:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid credentials",
                headers={"WWW-Authenticate": "Bearer"}
            )

        stmt = select(models.User).where(models.User.username == username)
        user = db.scalar(stmt)

        if not user:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="User not found",
                headers={"WWW-Authenticate": "Bearer"}
            )

        return user

    except JWTError as e:
        logger.error(f"Invalid token: {e}")
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid token",
            headers={"WWW-Authenticate": "Bearer"}
        )
