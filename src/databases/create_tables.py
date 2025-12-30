# create_tables.py
import logging
from src.databases.database import engine
from src.databases.models import Base

logger = logging.getLogger("ormatura")


def create_tables():
    Base.metadata.create_all(bind=engine)
    logger.info('Tables created')
