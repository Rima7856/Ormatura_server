<div align="center">

# 💬  Вас приветствет сервер Ormatura. Современный мессенджер для россиян
</div>

## 🛠️ Разработка и быстрый старт

```bash
# Создание окружения
python -m venv venv

# Активация окружения
venv\Scripts\activate  

# Зависимости сервера
cd server 
pip install -r requirements.txt

# Запуск сервера (из домашней директории cd .. после того шага)
python -m uvicorn server.app.main:app --reload

# Для отлючения сервера и бота надо Ctrl+C
^C

# Если терминал завис,то в другом окне терминала пишем
tasklist | findstr python 
# п.1

taskkill /PID {здесь номер второго столбца перед Console} /F
# Пример  taskkill /PID 27252 /F
# п.2
# Проверить, закончились процессы (п.1), если нет - п.2
 
taskkill /F /IM python.exe
# Все сессии в терминале


# Запуск контейнера на Windows (где -v - надо прописать путь к БД)
docker run -d --name ormatura_server_container -p 8000:8000 -v C:\My_Apps\Project_messenger\Ormatura_server\DATABASE_MESSENGER:/app/DATABASE_MESSENGER --restart unless-stopped ormatura_server_image

# Запуск контейнера на Linux 
docker run -d \
  --name ormatura_server_container \
  -p 8000:8000 \
  -v /srv/ormatura_server/DATABASE_MESSENGER:/app/DATABASE_MESSENGER \
  --restart unless-stopped \
  ormatura_server_image

# Остановка, потом удаление контейнера
docker stop ormatura_server_container
docker rm ormatura_server_container

```

## 📁 Структура проекта

**ИЗМЕНИТЬ СТРУКТУРУ!!!**

```text
Projet-messenjer/
├── 📱 client/                      # Android приложение (Kotlin)
│   └── ...                         # Исходный код клиента
│
├── 🖥️ server/                      # FastAPI сервер (Python)
│   ├── app/                        # Основное приложение
│   │   ├── __init__.py
│   │   ├── main.py                 # Главный файл FastAPI
│   │   ├── database.py             # Работа с БД
│   │   ├── models.py               # Модели данных
│   │   ├── schemas.py              # Pydantic схемы
│   │   ├── dependencies.py         # Зависимости приложения
│   │   └── routers/                # Маршруты API
│   │       ├── __init__.py
│   │       ├── auth.py             # Аутентификация
│   │       ├── users.py            # Пользователи
│   │       └── messages.py         # Сообщения
│   ├── requirements.txt            # Зависимости Python
│   └── Dockerfile                  # Контейнеризация
│
├── 🤖 auth_bot/                    # Telegram бот авторизации
│   ├── handlers/                   # Обработчики сообщений
│   │   ├── __init__.py
│   │   ├── start.py                # /start команда
│   │   ├── registration.py         # Регистрация
│   │   └── account.py              # Управление аккаунтом
│   ├── __init__.py
│   ├── main.py                     # Главный файл бота
│   ├── keyboards.py                # Инлайн-клавиатуры
│   ├── database.py                 # Работа с БД
│   ├── config.py                   # Конфигурация
│   └── requirements.txt            # Зависимости бота
│
├── 🗄️ database/                   # База данных
│   ├── migrations/                 # Миграции БД
│   │   ├── 001_init_tables.sql
│   │   └── 002_add_telegram_auth.sql
│   └── init.sql                    # Инициализация БД
│
├── 📚 docs/                       # Документация
│   ├── API.md                     # API документация
│   ├── BOT.md                     # Документация бота
│   └── SETUP.md                   # Руководство установки
│
├── ⚙️ .github/                    # GitHub Actions
│   └── workflows/
│       ├── ci-cd.yml              # CI/CD пайплайн
│       └── tests.yml              # Автотесты
│
├── 🙈 .gitignore                  # Git ignore правила
├── 🐳 docker-compose.yml          # Docker Compose
└── 📖 README.md                   # Этот файл
```

## 📊 Компоненты системы

| Компонент | Технологии                              | Назначение                         |
|-----------|-----------------------------------------|------------------------------------|
| **📱 Client** | Kotlin, Android SDK, Aiogram, Python    | Мобильное приложение, Telegram-авторизация |
| **🖥️ Server** | FastAPI                                 | Backend API                        |
| **🗄️ Database** | SQLalchemy: SQLlite(начало), PostgreSQL | Хранение данных                    |

---

<div align="center">


Ошибки от пользователей: DATABASE_MESSENGER/questions_from_id_user



**Разработано [Ogle](https://github.com/Rima7856), [Mathew](https://github.com/matvejg23854-afk)** 👩‍💻

</div>
