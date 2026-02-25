import logging

from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import HTTPBearer
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from src.app.schemas import UserBase, UsernameStr
# from src.app.routers.settings.templates.schemas import ChangeUsernameResponse
# from src.app.databases.models import User
from src.app.routers.jwt.last_seen import get_current_user_and_update_last_seen
from src.app.databases.dependencies import get_db

security = HTTPBearer()
logger = logging.getLogger("ormatura")
logger.info('Router starting')


router = APIRouter()


def update_username(user, new_username: str, db: Session = Depends(get_db)):
    if not user:
        return False, "Пользователь не найден"  # пользователь не найден
    user.username = new_username

    try:
        db.commit()
        return True, new_username
    except IntegrityError:
        return False, "Username уже существует"


@router.patch("/username", response_model=UserBase)
def change_username(new_user: UserBase,
                    user=Depends(get_current_user_and_update_last_seen),
                    db: Session = Depends(get_db)):
    new_username = new_user.username

    status, error = update_username(user, new_username, db)
    if not status:
        raise HTTPException(status_code = 400, detail = error)

    return UserBase(username=new_username)


