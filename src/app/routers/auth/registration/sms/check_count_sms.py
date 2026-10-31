from fastapi import Depends, HTTPException, status
from sqlalchemy.orm import Session
from src.app.databases.dependencies import get_db
from src.app.databases.models import SmsRegistration
from datetime import datetime, UTC, timedelta

GLOBAL_MAX_COUNT_SEND_SMS = 4

def check_count_sms(record: SmsRegistration, db: Session = Depends(get_db)):
    now = datetime.now(UTC)

    if record and record.send_count is not None:
        if record.send_count >= GLOBAL_MAX_COUNT_SEND_SMS:
            record.blocked_until = now + timedelta(hours=24)
            db.commit()
            db.refresh(record)

            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,
                detail='Превышен лимит отправки смс. Блокировка до '
                       f'{record.blocked_until.strftime("%Y/%m/%d %H:%M:%S")}')

    return record
