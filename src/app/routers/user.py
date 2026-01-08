import logging
from src.app.routers.auth.auth_server import SECRET_KEY_FOR_TOKEN, ALGORITHM
from sqlalchemy.orm import Session
from src.app.databases import models
from jose import jwt, JWTError
from sqlalchemy import select


logger = logging.getLogger("ormatura")


def get_current_user(token: str, db: Session):
    try:
        payload = jwt.decode(token, SECRET_KEY_FOR_TOKEN, algorithms=[ALGORITHM])
        username = payload.get("sub")
        if not username:
            return None

        stmt = select(models.User).where(models.User.username == username)
        user = db.scalar(stmt)
        return user

    except JWTError as e:
        logging.exception(e)
        return None
