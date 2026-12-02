from typing import AsyncGenerator
from sqlalchemy.ext.asyncio import AsyncSession
from src.app.databases.database import AsyncSessionLocal


async def get_db() -> AsyncGenerator[AsyncSession, None]:
    async with AsyncSessionLocal() as db:
        yield db
