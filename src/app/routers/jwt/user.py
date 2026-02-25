from sqlalchemy.orm import Session
import jwt
from sqlalchemy import select
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from fastapi import Depends, HTTPException, status

import logging
from src.app.routers.auth.login import SECRET_KEY_FOR_TOKEN, ALGORITHM
from src.app.databases import models
from src.app.databases.dependencies import get_db


security = HTTPBearer()
logger = logging.getLogger("ormatura")


def get_current_user(
        credentials: HTTPAuthorizationCredentials = Depends(security),
        db: Session = Depends(get_db)
):
    token = credentials.credentials

    try:
        payload = jwt.decode(token, SECRET_KEY_FOR_TOKEN, algorithms=[ALGORITHM])
        user_id_str: str = payload.get("sub")

        if not user_id_str:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid credentials",
                headers={"WWW-Authenticate": "Bearer"}
            )

        stmt = select(models.User).where(models.User.id == user_id_str)
        user = db.scalar(stmt)

        if not user:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="User not found",
                headers={"WWW-Authenticate": "Bearer"}
            )

        return user

    except (jwt.PyJWTError, ValueError) as e:
        logger.error(f"Invalid token or payload: {e}")
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid token",
            headers={"WWW-Authenticate": "Bearer"}
        )
