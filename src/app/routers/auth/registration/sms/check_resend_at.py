from fastapi import HTTPException, status

from src.app.databases.models import SmsRegistration
from datetime import datetime, UTC


def check_resend_at(record: SmsRegistration):
    now = datetime.now(UTC)

    if record and record.resend_at is not None:
        if record.resend_at > now:
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,
                detail='Подождите. Повторная отправка доступна после '
                       f'{record.resend_at.strftime("%Y/%m/%d %H:%M:%S")}')

    return record
