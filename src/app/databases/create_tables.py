import logging

from src.app.databases.database import engine
from src.app.databases.models import Base

logger = logging.getLogger("ormatura")


async def create_tables():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    logger.info('Tables created')
