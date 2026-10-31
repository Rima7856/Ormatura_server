from sqlalchemy.orm import Session
from src.app.databases.models import SmsStats, SmsIpBlocked, SmsPhonesBlocked, SmsRegistration, SmsIpAdresses

from sqlalchemy.dialects.postgresql import insert


def increment_global_sms(db: Session):
    stmt = insert(SmsStats).values(id=1, total_sms_sent=1)

    stmt = stmt.on_conflict_do_update(
        index_elements=['id'],
        set_=dict(total_sms_sent=SmsStats.total_sms_sent + 1)
    )

    db.execute(stmt)
    db.commit()


def add_one_to_blocked_phone(phone: str, db: Session):
    stmt = insert(SmsPhonesBlocked).values(phone_number=phone, count_blocked=1)

    stmt = stmt.on_conflict_do_update(
        index_elements=['phone'],
        set_=dict(count_blocked=SmsPhonesBlocked.count_blocked + 1)
    )

    db.execute(stmt)
    db.commit()


def add_one_to_blocked_ip(ip: str, db: Session):
    stmt = insert(SmsIpBlocked).values(ip=ip, count_blocked=1)

    stmt = stmt.on_conflict_do_update(
        index_elements=['ip'],
        set_=dict(count_blocked=SmsIpBlocked.count_blocked + 1)
    )

    db.execute(stmt)
    db.commit()


def add_one_to_count_in_sms_ip(ip: str, db: Session):
    stmt = insert(SmsIpAdresses).values(ip=ip, count_wrong=1)

    stmt = stmt.on_conflict_do_update(
        index_elements=['ip'],
        set_=dict(count_wrong=SmsIpAdresses.count_wrong + 1)
    )

    db.execute(stmt)
    db.commit()