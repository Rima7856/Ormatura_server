from sqlalchemy.orm import Session
from typing import Optional

from src.app.schemas import PhoneStr
from src.app.databases.models import SmsRegistration

def get_record_by_phone(phone: PhoneStr, db: Session) -> Optional[SmsRegistration]:
    return db.query(SmsRegistration).filter_by(phone_number=phone).first()
