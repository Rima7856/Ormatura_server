from sqlalchemy import Column, String, ForeignKey, DateTime, Text
from sqlalchemy.orm import relationship
from datetime import datetime, UTC
import uuid

from src.app.databases.database import Base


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
