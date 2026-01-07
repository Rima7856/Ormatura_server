# app/routers/auth_server.py
import logging

from fastapi import APIRouter, Depends, HTTPException, Header
from sqlalchemy.orm import Session

from jose import jwt
from datetime import datetime, timedelta

from src.app.schemas import UserRegister, UserResponse, UserCreate, UserResponseLogin
from src.app.databases.models import User
from src.app.databases.dependencies import get_db
from src.app.routers.auth.hashing_pass import pwd_context
from src.app.routers.auth.registration import register_user
from src.settings import settings

logger = logging.getLogger("ormatura")
logger.info('Router starting')

SECRET_KEY_FOR_TG_BOT, SECRET_KEY_FOR_TOKEN = settings.SECRET_KEY_FOR_TG_BOT, settings.SECRET_KEY_FOR_TOKEN

ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60


router = APIRouter(prefix="/auth", tags=["Auth"])


def create_access_token(data: dict, expires_delta: timedelta | None = None):
    to_encode = data.copy()
    expire = datetime.utcnow() + (expires_delta or timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES))
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY_FOR_TOKEN, algorithm=ALGORITHM)


# app/routers/auth_server.py
@router.post("/register", response_model=UserResponse)
def register(user: UserRegister,
             db: Session = Depends(get_db),
             secret_key: str = Header(None, alias="X-Secret-Key")
             ):

    if SECRET_KEY_FOR_TG_BOT != secret_key:
        raise HTTPException(status_code=403, detail='Forbideden')
    status_code, message_text, user_data = register_user(
        db,
        user.phone_number,
        user.username,
        user.password
    )

    if status_code == 200:
        return user_data
    else:
        raise HTTPException(status_code=status_code, detail=message_text)


@router.post("/login", response_model=UserResponseLogin)
def login(user: UserCreate, db: Session = Depends(get_db)):
    db_user = db.query(User).filter(User.username == user.username).first()
    if not db_user or not pwd_context.verify(user.password, db_user.hashed_password):
        raise HTTPException(status_code=401, detail="Неверный логин или пароль")

    token = create_access_token({"sub": db_user.username})
    return {"access_token": token, "token_type": "bearer"}
