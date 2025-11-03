# create_tables.py
from general.database import engine
from general.models import Base

def create_tables():
    """Создает все таблицы в базе данных"""
    Base.metadata.create_all(bind=engine)