import asyncio
import time
from src.app.databases.database import AsyncSessionLocal
from src.app.databases import models

async def main():
    async with AsyncSessionLocal() as db:
        times = []
        for _ in range(100):
            start = time.perf_counter()
            user = await db.get(models.User,"09d95c96-5cf4-4be5-9bc3-6b2541809ab6", populate_existing=True)
            times.append(time.perf_counter() - start)
        avg_time = (sum(times) / len(times)) * 1000
        print(f"Среднее время (100 запросов): {avg_time:.4f} мс")
        print(f"Пользователь найден: {user is not None}")
if __name__ == "__main__":
    asyncio.run(main())
