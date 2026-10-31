from fastapi import Depends, HTTPException, status
from sqlalchemy.orm import Session
from src.app.databases.dependencies import get_db
from src.app.databases.models import SmsRegistration
from src.app.schemas import PhoneStr
from datetime import datetime, UTC
from src.app.routers.auth.registration.sms.add_one_to import add_one_to_blocked_phone, add_one_to_count_in_sms_ip


def check_number_blocked(phone: PhoneStr, db: Session = Depends(get_db)) -> PhoneStr:
    now = datetime.now(UTC)

    record = db.query(SmsRegistration).filter(SmsRegistration.phone_number == phone).first()

    if record and record.blocked_until:
        if now < record.blocked_until:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=f"Номер {phone} временно ограничен в отправке смс до "
                       f"{record.blocked_until.strftime('%d.%m.%Y %H:%M')}"
            )

        add_one_to_blocked_phone(phone, db)
        if record.ip is not None:
            add_one_to_count_in_sms_ip(record.ip, db)

        # Удаляем запись о блокировке из основной таблицы
        db.delete(record)
        db.commit()

    return phone
