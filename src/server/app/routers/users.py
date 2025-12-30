# app/routers/users.py
import logging
logger = logging.getLogger("ormatura")

logger.info('Router starting')

from alembic.util import status
from fastapi import APIRouter, Depends, Header, HTTPException, status
from sqlalchemy.orm import Session
from src.server.app.schemas import UserListResponse, PhoneStr, UserInDBbyPhone
from src.databases import models
from src.databases.dependencies import get_db
from src.settings import get_config

data = get_config(True)

SECRET_KEY_FOR_TG_BOT=data.get('tg_bot')

router = APIRouter(prefix="/users", tags=["Users"])

@router.get("/", response_model=UserListResponse)
def get_users(db: Session = Depends(get_db)):
    return {'data': db.query(models.User).all()}


# @router.get('/indefications', response_model=list[UserPhoneResponse])
# def get_indefications(db: Session = Depends(get_db),
#     secret_key: str = Header(None, alias="X-Secret-Key")):
#     if SECRET_KEY_FOR_TG_BOT != secret_key:
#         raise HTTPException(status_code=403, detail='Forbideden')
#     return db.query(models.User.phone_number).all()

@router.get('/user_in_db', response_model=UserInDBbyPhone)
def user_in_db(db: Session = Depends(get_db),
             phone_number_user: str = Header(None, alias="X-Phone-Number"),
             secret_key: str = Header(None, alias="X-Secret-Key")
             ):
    if SECRET_KEY_FOR_TG_BOT != secret_key:
        raise HTTPException(status_code=403, detail='Forbideden')
    if not PhoneStr(phone_number_user):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid phone number format. Required format: begins with '+' and contains 10-15 digits."
        )
    list_all_user_indefications = db.query(models.User.phone_number).all()
    if_user_in_bd = any(u[0] == phone_number_user for u in list_all_user_indefications)

    return UserInDBbyPhone(user_in_db=if_user_in_bd)
