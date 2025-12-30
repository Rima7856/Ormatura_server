# create_tables.py
import logging
logger = logging.getLogger("ormatura")
from src.databases.database import engine
from src.databases.models import Base

def create_tables():
    Base.metadata.create_all(bind=engine)
    logger.info(f'Tables created')