ЭТАП 2 — ACCESS + REFRESH (2 недели)
    🔹 1. Сделать полноценный login
        Возвращает:
        {
        "access_token": "...",
        "refresh_token": "..."
        }
    🔹 2. Реализовать /refresh
        По refresh → возвращает новый access.
    🔹 3. Клиентская логика
        access живёт 60 минут
        refresh — 30 дней
        при 401 → автоматически делает /refresh
        при истечении refresh → требует логин заново
    🔹 4. Хранение токенов
        access  в памяти приложения
        refresh в local storage / sqlite / shared prefs / etc.


ЭТАП 3 — WebSockets (2 недели)
    Самая сложная часть, но вполне реальная.
    🔹 1. Эндпоинт подключения
        /ws/chat/{chat_id}
    🔹 2. Авторизация в WebSocket
        Передавать access-token в query/header.
    🔹 3. Реализовать:
        отправку сообщений
        получение новых сообщений в реальном времени
        уведомления "прочитано" / "не прочитано"
        присоединение/отключение пользователей
    🔹 4. Connection manager
        Менеджер подключений:
        class ConnectionManager:
            active_connections: dict[user_id, websocket]


ЭТАП 4 — Статусы прочитано/непрочитано (1 неделя)
    🔹 Реализовать:
        таблица message_reads (id, message_id, user_id, timestamp)
        событие WebSocket — "message_read"
        клиент отправляет read-событие при открытии чата


ЭТАП 5 — .env + Docker (1 неделя)
    Лёгкий этап, но обязательный, если хочешь реальный проект.
    🔹 .env
        DB_URL
        SECRET_KEY
        ACCESS_EXPIRE
        REFRESH_EXPIRE
    🔹 Docker
        Сделать docker-compose:
        fastapi
        postgres
        nginx (опционально)
ЭТАП 6 — Позже: сессии (1 неделя)
    После access/refresh можно перейти на долгоживущие сессии.
    🔹 Таблица sessions
        id
        user_id
        device_id
        expires_at
        last_used_at
    🔹 Поведение:
        клиент отправляет session_id в каждом запросе
        если пользователь активен → продлеваем срок жизни
        если месяц не заходил → сессия мёртвая


⏳ ИТОГО ПО ВРЕМЕНИ
    Этап	Длительность
    Чистка проекта	1 неделя
    Access + Refresh	2 недели
    WebSockets	2 недели
    Чтение сообщений	1 неделя
    .env + Docker	1 неделя
    Долгие сессии	1 неделя
    Всего	8 недель (2 месяца)