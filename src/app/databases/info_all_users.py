import asyncio
import logging
from sqlalchemy import select
from src.app.databases.database import AsyncSessionLocal
from src.app.databases.models import User

logger = logging.getLogger("ormatura")


async def get_all_users():
    async with AsyncSessionLocal() as db:
        try:
            result = await db.execute(select(User))
            users = result.scalars().all()
            logger.info("Получено %s пользователей из базы", len(users))
            return users
        except Exception:
            logger.exception("Ошибка при получении пользователей")
            raise

async def main():
    users = await get_all_users()
    for user in users:
        print(
            f"ID: {user.id}",
            "",
            f"Phone: {user.phone_number[:2] + len(user.phone_number[2:]) * '*'}",
            f"Username: {user.username}",
            f"Password hash length: {len(user.hashed_password)}",
            f"Created (Moscow): {user.created_at}",
            f"UTC: {user.created_at}",
            sep="\n",
        )
        print()
if __name__ == "__main__":
    asyncio.run(main())
