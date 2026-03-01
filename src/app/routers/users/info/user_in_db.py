from fastapi import APIRouter, Header, HTTPException, status
from src.app.routers.users.templates.schemas import UserInDBbyPhone
from src.app.schemas import PhoneStr
from src.app.routers.users.user_list import (Session,
                                             Depends,
                                             get_db,
                                             models,
                                             logger)
from src.settings import settings


router = APIRouter()
logger.info('Endpoint starting')
SECRET_KEY_FOR_TG_BOT = settings.SECRET_KEY_FOR_TG_BOT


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
    users = db.query(models.User.id, models.User.phone_number).all()

    user_id = next((u[0] for u in users if u[1] == phone_number_user), None)

    if_user_in_bd = user_id is not None

    return UserInDBbyPhone(user_in_db=if_user_in_bd, id=user_id)
