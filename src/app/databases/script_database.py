import asyncio
from sqlalchemy import text
from src.app.databases.database import engine


async def main():
    async with engine.begin() as conn:
        await conn.execute(
            text("ALTER TABLE users ADD COLUMN IF NOT EXISTS avatar_url TEXT")
        )


if __name__ == "__main__":
    asyncio.run(main())