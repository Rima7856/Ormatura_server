# app/routers/auth.py
from fastapi import APIRouter, Depends, HTTPException, Header
from sqlalchemy.orm import Session
from passlib.context import CryptContext

from jose import jwt
from datetime import datetime, timedelta

from ..schemas import UserRegister, UserResponse, UserCreate
from databases.models import User
from databases.dependencies import get_db
from auth.registration import register_user
from auth.config import SECRET_KEY_FOR_REGISTRATION
SECRET_KEY = "your-secret-key"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60


pwd_context = CryptContext(schemes=["sha256_crypt"], deprecated="auto")
router = APIRouter(prefix="/auth", tags=["Auth"])

def create_access_token(data: dict, expires_delta: timedelta | None = None):
    to_encode = data.copy()
    expire = datetime.utcnow() + (expires_delta or timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES))
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)


# app/routers/auth.py
@router.post("/register", response_model=UserResponse)
def register(user: UserRegister,
             db: Session = Depends(get_db),
             secret_key: str = Header(None, alias="X-Secret-Key")
             ):

    if SECRET_KEY_FOR_REGISTRATION != secret_key:
        raise HTTPException(status_code=403, detail='Forbideden')
    success, message_text, user_data = register_user(
        db,
        user.user_id_tg_bot,
        user.username,
        user.password
    )

    if success:
        return user_data
    else:
        raise HTTPException(status_code=400, detail=message_text)



# @router.get("/check-user/{user_id_tg_bot}")
# def check_user_exists(user_id_tg_bot: int, db: Session = Depends(get_db)):
#     """Проверяет существование пользователя по Telegram ID"""
#     user = db.query(User).filter(
#         User.user_id_tg_bot == user_id_tg_bot
#     ).first()
#
#     if user:
#         return {"exists": True}
#     else:
#         raise HTTPException(status_code=404, detail="User not found")
#
#
# @router.put("/auth/user/{user_id_tg_bot}/username")
# def update_username(user_id_tg_bot: int, user_data: dict, db: Session = Depends(get_db)):
#     user = db.query(User).filter(User.user_id_tg_bot == user_id_tg_bot).first()
#     if not user:
#         raise HTTPException(status_code=404, detail="User not found")
#
#     # Проверяем, не занят ли новый username
#     existing_user = db.query(User).filter(
#         User.username == user_data["username"],
#         User.user_id_tg_bot != user_id_tg_bot
#     ).first()
#     if existing_user:
#         raise HTTPException(status_code=400, detail="Username already taken")
#
#     user.username = user_data["username"]
#     db.commit()
#     return {"message": "Username updated successfully"}
#
# @router.put("/auth/user/{user_id_tg_bot}/password")
# def update_password(user_id_tg_bot: int, user_data: dict, db: Session = Depends(get_db)):
#     user = db.query(User).filter(User.user_id_tg_bot == user_id_tg_bot).first()
#     if not user:
#         raise HTTPException(status_code=404, detail="User not found")
#
#     hashed_password = pwd_context.hash(user_data["password"])
#     user.hashed_password = hashed_password
#     db.commit()
#     return {"message": "Password updated successfully"}
#
# @router.get("/user/{user_id_tg_bot}", response_model=UserResponse)
# def get_user_by_tg_id(user_id_tg_bot: int, db: Session = Depends(get_db)):
#     """Получает пользователя по Telegram ID"""
#     user = db.query(User).filter(
#         User.user_id_tg_bot == user_id_tg_bot
#     ).first()
#
#     if not user:
#         raise HTTPException(status_code=404, detail="User not found")
#
#     return user

@router.post("/login")
def login(user: UserCreate, db: Session = Depends(get_db)):
    db_user = db.query(User).filter(User.username == user.username).first()
    if not db_user or not pwd_context.verify(user.password, db_user.hashed_password):
        raise HTTPException(status_code=401, detail="Invalid credentials")

    token = create_access_token({"sub": db_user.username})
    return {"access_token": token, "token_type": "bearer"}