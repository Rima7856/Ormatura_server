import logging
from operator import index
from datetime import datetime, timedelta, UTC

from fastapi import APIRouter, Depends, Request, HTTPException
from fastapi.openapi.utils import status_code_ranges
from sqlalchemy.orm import Session
from typing import Optional
import random

from src.app.schemas import NewUser
from src.app.routers.auth.registration.sms.get_record import get_record_by_phone
from src.app.routers.auth.registration.sms.sms_gateway import send_message
from src.app.databases.models import SmsRegistration, User, SmsIpAdresses, SmsStats
from src.app.databases.dependencies import get_db
# from src.app.schemas import UserResponse, PhoneStr
from src.app.routers.auth.templates.schemas import UserRegister
from src.settings import settings
from src.app.routers.auth.registration.check_user import check_user
from src.app.routers.auth.registration.sms.check_number import check_number_blocked
from src.app.routers.auth.registration.sms.check_count_sms import check_count_sms
from src.app.routers.auth.registration.sms.check_ip import check_ip_blocked
from src.app.routers.auth.registration.sms.check_resend_at import check_resend_at

logger = logging.getLogger("ormatura")
router = APIRouter(dependencies=[Depends(check_ip_blocked)])
SECRET_KEY_FOR_TG_BOT, SECRET_KEY_FOR_TOKEN = settings.SECRET_KEY_FOR_TG_BOT, settings.SECRET_KEY_FOR_TOKEN


@router.post("/register_send_code") # , response_model=UserResponse
async def register_send_code(request: Request,
                             user: UserRegister,
                             db: Session = Depends(get_db),
                             ip: str = Depends(check_ip_blocked)):
    phone = check_number_blocked(user.phone_number, db)
    record = get_record_by_phone(phone, db)

    new_user: NewUser = check_user(user, db)

    if record is not None:
        record = check_count_sms(record, db)

    check_resend_at(record)

    code_send = f"{random.randint(0, 999999):06}"

    if record is not None and record.send_count > 0:
        index_phone = 1
    else:
        index_phone = 0

    send_phone = await send_message(
        db=db,
        phone=phone,
        code_sent=code_send,
        client_httpx=request.app.state.http_client,
        index_phone=index_phone
    )

    logger.info(f'Сообщение с номера {send_phone} отправлено')

    #
    # if record is None:
    #     record = SmsRegistration(
    #         phone_number=phone,
    #         user=new_user,
    #         code=code_send,
    #         send_count=1,
    #         ip=ip
    #     )
    # else:
    #     record = SmsRegistration(
    #         phone_number=phone,
    #         user=new_user,
    #         code=code_send,
    #         ip=ip,
    #
    #     )













    return 'OK'
    # return user
