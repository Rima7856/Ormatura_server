from pydantic import BaseModel
from sqlalchemy import Column, String, ForeignKey, DateTime, Text, Integer, JSON
from sqlalchemy.orm import relationship
from datetime import datetime, UTC, timedelta
import uuid
from src.app.databases.database import Base
from src.app.schemas import NewUser

def create_id_f():
    user_id = uuid.uuid4()
    return str(user_id)


class Message(Base):
    __tablename__ = "messages"

    id = Column(String(36), primary_key=True, default=create_id_f)
    content = Column(Text, nullable=False)
    sender_id = Column(String(36), ForeignKey('users.id'), nullable=False)
    receiver_id = Column(String(36), ForeignKey('users.id'), nullable=False)
    timestamp = Column(DateTime(timezone=True), default=lambda: datetime.now(UTC))

    # Отношения
    sender = relationship("User", foreign_keys=[sender_id], back_populates="messages_sent")
    receiver = relationship("User", foreign_keys=[receiver_id], back_populates="messages_received")


class User(Base):
    __tablename__ = "users"

    id = Column(String(36), primary_key=True, default=create_id_f)
    phone_number = Column(String(12), nullable=False)
    username = Column(String(50), unique=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)
    created_at = Column(DateTime(timezone=True), default=lambda: datetime.now(UTC))
    last_seen = Column(DateTime(timezone=True), default=lambda: datetime.now(UTC))
    avatar_url = Column(String or None, nullable=True, default=None)

    # Отношения (правильные названия)
    messages_sent = relationship("Message", foreign_keys="Message.sender_id", back_populates="sender")
    messages_received = relationship("Message", foreign_keys="Message.receiver_id", back_populates="receiver")


class SmsRegistration(Base):
    __tablename__ = "sms_registration"

    phone_number = Column(String(12), nullable=False, primary_key=True)
    user = Column(JSON, nullable=True)
    code = Column(String(6), nullable=True)
    # время, через которое доступно новое смс (+1 минута с момента отправки)
    send_count = Column(Integer, default=0, nullable=False) # счетчик смс

    resend_at = Column(DateTime(timezone=True), default=lambda: datetime.now(UTC)+ timedelta(minutes=1), nullable=False)
    expires_at = Column(DateTime(timezone=True), default=lambda: datetime.now(UTC)+ timedelta(minutes=15), nullable=False) # время, через которое код смс удаляется с сервера (+15 минут с момента отправки)
    blocked_until = Column(DateTime(timezone=True), default=None) # время через которое
    # обновляется ячейка, если прошло по счетчику более 4х смс (+24 часа от времени отправки 4го см) или время, когда произошло 5 ошибок при вводе кода + 24 часа

    count_wrong = Column(Integer, default=0, nullable=False) # количество ошибок ввода кода, не более 5
    ip = Column(String(255), nullable=False) # ip, с которого пришел запрос на сервер



class SmsIpAdresses(Base):
    __tablename__ = "sms_ip_adresses"

    ip = Column(String(255), nullable=False, primary_key=True)
    count_wrong = Column(Integer, default=0) # счетчик количества попыток создать новый номер телефона (неудачи)
    blocked_until = Column(DateTime(timezone=True), default=None) # время, через которое обновиться данный ip адрес



class SmsStats(Base):
    __tablename__ = "sms_stats"

    id = Column(Integer, primary_key=True, default=1)
    total_sms_sent = Column(Integer, default=0)


class SmsPhonesBlocked(Base):
    __tablename__ = "sms_blocked"

    phone_number = Column(String(12), nullable=False, primary_key=True)
    count_blocked = Column(Integer, default=0)


class SmsIpBlocked(Base):
    __tablename__ = "sms_ip_blocked"

    ip = Column(String(255), nullable=False, primary_key=True)
    count_blocked = Column(Integer, default=0)
