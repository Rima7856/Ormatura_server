# create_tables.py
import logging
from src.app.databases.database import engine
from src.app.databases.models import Base

logger = logging.getLogger("ormatura")


def create_tables():
    Base.metadata.create_all(bind=engine)
    logger.info('Tables created')
