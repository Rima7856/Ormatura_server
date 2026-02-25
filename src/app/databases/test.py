import time
from src.app.databases.dependencies import get_db
from src.app.databases import models

# Извлекаем сессию из генератора
db_gen = get_db()
db = next(db_gen)

try:
    times = []
    for _ in range(100):
        start = time.perf_counter()
        user = db.get(models.User, "09d95c96-5cf4-4be5-9bc3-6b2541809ab6")
        times.append(time.perf_counter() - start)

    avg_time = (sum(times) / len(times)) * 1000
    print(f"⏱ Среднее время (из 100 попыток): {avg_time:.4f} мс")


finally:
    # Обязательно закрываем генератор, чтобы вернуть соединение в пул
    db_gen.close()
