## 📁 Структура проекта

```text
Ormatura_server/
├── 🗄️ DATABASE_MESSENGER/          # База данных SQLite
│   └── messenger.db                # Файл базы данных
│
├── 🐳 Dockerfile                   # Контейнеризация сервера
├── 📖 README.md                     # Основная документация проекта
└── 📂 src/                         # Исходный код проекта
    ├── 🔐 auth/                    # Аутентификация
    │   ├── hashing_pass.py         # Хэширование паролей
    │   └── registration.py         # Регистрация пользователей
    │
    ├── ⚙️ core/                     # Основные сервисы и утилиты
    │   ├── logger.py               # Настройка логирования
    │   └── logs/                   # Логи приложения
    │       ├── all.log             # Все логи
    │       └── errors.log          # Только ошибки
    │
    ├── 🗄️ databases/               # Работа с базой данных
    │   ├── create_id.py            # Генерация идентификаторов
    │   ├── create_tables.py        # Создание таблиц
    │   ├── database.py             # Соединение с БД
    │   ├── dependencies.py         # Зависимости базы данных
    │   ├── info_all_users.py       # Получение данных всех пользователей
    │   └── models.py               # ORM-модели
    │
    ├── 📚 docs/                     # Документация
    │   ├── API.md                   # API документация
    │   ├── BOT.md                   # Документация по боту
    │   ├── SETUP.md                 # Руководство установки
    │   └── STRUCTURE.md             # Этот файл
    │
    ├── 📜 requirements/            # Зависимости проекта
    │   ├── requirements.txt        # Основные зависимости
    │   ├── requirements.dev.txt    # Dev-зависимости
    │   └── working_with_requirements.py # Скрипт для работы с requirements
    │
    ├── 🖥️ app/
    │       ├── main.py             # Главный файл FastAPI
    │       ├── schemas.py          # Pydantic схемы
    │       └── routers/           # Маршруты API
    │           ├── auth_server.py  # Аутентификация
    │           ├── chats.py        # Чаты
    │           ├── current_user.py # Текущий пользователь
    │           ├── identified_router.py # Идентификация маршрутов
    │           ├── messages/       # Работа с сообщениями
    │           │   ├── conversatinon.py
    │           │   ├── messages.py
    │           │   └── my_messages.py
    │           ├── support.py      # Поддержка
    │           └── users.py        # Пользователи
    │
    └── settings.py                # Настройки проекта

```
### tree | grep -v '__pycache__' | grep -v '\.pyc$'