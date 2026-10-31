import logging
import httpx
from typing import Annotated, Optional
from sqlalchemy.orm import Session
from fastapi import HTTPException
from pydantic import Field

from src.app.routers.auth.registration.sms.add_one_to import increment_global_sms
from src.settings import settings
from src.app.schemas import PhoneStr


CodeType = Annotated[str, Field(min_length=6, max_length=6, pattern=r"^\d{6}$")]

logger = logging.getLogger("ormatura")
API_KEY = settings.API_KEY_SMS_SEND
phone_numbers = (settings.PHONE_NUMBER_1, settings.PHONE_NUMBER_2)


async def send_message(db: Session,
                       phone: PhoneStr,
                       code_sent: CodeType,
                       client_httpx: httpx.AsyncClient,
                       index_phone: int = 0) -> str:
    url = "https://api.httpsms.com/v1/messages/send"
    headers = {"x-api-key": API_KEY, "Content-Type": "application/json"}
    data = {
        "content": f"ORMATURA\nВаш код регистрации: {code_sent}",
        "from": phone_numbers[index_phone],
        "to": phone
    }

    try:
        response = await client_httpx.post(url, json=data, headers=headers)
        response.raise_for_status()

        increment_global_sms(db)
        return phone_numbers[index_phone]

    except (httpx.RequestError, httpx.HTTPStatusError) as e:
        if index_phone == 0:
            logger.warning(f"Первый номер {phone_numbers[0]} подвел, пробуем второй...")
            new_phone = await send_message(db, phone, code_sent, client_httpx, 1)

            return new_phone
        # Если упал уже и ВТОРОЙ номер — кидаем ошибку
        logger.error(f"Все номера провалены. Ошибка: {e}")
        raise HTTPException(status_code=500, detail='Server error')