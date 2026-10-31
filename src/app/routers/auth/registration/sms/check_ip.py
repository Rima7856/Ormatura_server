from fastapi import Request, Depends, HTTPException, status
from sqlalchemy.orm import Session
# from sqlalchemy import update
from src.app.databases.dependencies import get_db
from src.app.databases.models import SmsIpAdresses
from datetime import datetime, UTC
from src.app.routers.auth.registration.sms.add_one_to import add_one_to_blocked_ip


def check_ip_blocked(request: Request, db: Session = Depends(get_db)):
    client_ip = request.client.host
    now = datetime.now(UTC)

    record = db.query(SmsIpAdresses).filter(SmsIpAdresses.ip == client_ip).first()

    if record and record.blocked_until:
        if now < record.blocked_until:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Ваш IP временно заблокирован"
            )
        else:
            add_one_to_blocked_ip(client_ip, db)
            db.delete(record)
            db.commit()

            return client_ip

    return client_ip
