# 🚀 Projet-messenjer - Современный мессенджер

**ИЗМЕНИТЬ СТРУКТУРУ!!!**

## 📁 Структура проекта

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

## 🚀 Быстрый старт

```bash
# Клонируйте репозиторий
git clone https://github.com/Rima7856/Projet-messenjer.git
cd Projet-messenjer

# Настройте окружение
echo "BOT_TOKEN=ваш_токен_бота" > .env

# Запустите через Docker
docker-compose up -d
```

## 🛠️ Разработка

```bash
# Создание окружения
python -m venv venv

# Активация окружения
venv\Scripts\activate  

# Зависимости сервера
cd server 
pip install -r requirements.txt

# Зависимости бота (из домашней директории cd .. после того шага)

cd auth/auth_bot 
pip install -r requirements.txt

# Запуск сервера (из домашней директории cd .. (x2) после того шага)
python -m uvicorn server.app.main:app --reload

# Запуск бота  (можно запустить в другом окне терминала) (из домашней директории cd .. после того шага)
python -m auth.auth_bot.main

# Для отлючения сервера и бота надо Ctrl+C
^C

# Если терминал завис,то в другом окне терминала пишем
tasklist | findstr python 
# п.1

taskkill /PID {здесь номер второго столбца перед Console} /F
# Пример  taskkill /PID 27252 /F
# п.2
# Проверить, закончились процессы (п.1), если нет - п.2


```
Ошибки от пользователей: databases/questions_from_id_user
## 📊 Компоненты системы

| Компонент | Технологии                              | Назначение |
|-----------|-----------------------------------------|------------|
| **📱 Client** | Kotlin, Android SDK                     | Мобильное приложение |
| **🖥️ Server** | FastAPI, PostgreSQL                     | Backend API |
| **🤖 Auth Bot** | Aiogram, Python                         | Telegram-авторизация |
| **🗄️ Database** | SQLalchemy: SQLlite(начало), PostgreSQL | Хранение данных |

---

<div align="center">

**Разработано [Rima7856](https://github.com/Rima7856), [Mathew](https://github.com/matvejg23854-afk)** 👩‍💻

</div>
