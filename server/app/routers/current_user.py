from ..routers.auth import SECRET_KEY_FOR_TOKEN, ALGORITHM
from sqlalchemy.orm import Session
from databases import models
from jose import jwt, JWTError
from sqlalchemy import select

def get_current_user(token: str, db: Session):
    try:
        payload = jwt.decode(token, SECRET_KEY_FOR_TOKEN, algorithms=[ALGORITHM])
        username = payload.get("sub")
        if not username:
            return None

        # Используем современный синтаксис SQLAlchemy 2.x
        stmt = select(models.User).where(models.User.username == username)
        user = db.scalar(stmt)
        return user

    except JWTError:
        return None
