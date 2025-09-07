# 🚀 Projet-messenjer - Modern Messenger Platform

<div align="center">

![Python](https://img.shields.io/badge/Python-3.9+-blue?logo=python)
![FastAPI](https://img.shields.io/badge/FastAPI-0.68+-green?logo=fastapi)
![Kotlin](https://img.shields.io/badge/Kotlin-Android-orange?logo=kotlin)
![Aiogram](https://img.shields.io/badge/Aiogram-3.0+-blue?logo=telegram)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-13+-blue?logo=postgresql)

*Мессенджер нового поколения с Telegram-авторизацией и Android-клиентом*

[📖 Документация](#-документация) • [🚀 Быстрый старт](#-быстрый-старт) • [🏗️ Архитектура](#-архитектура) • [🛠️ Разработка](#-разработка)

</div>

## 📁 Структура проекта

```bash
Projet-messenjer/
├── 📱 client/                 # Android приложение (Kotlin)
│   └── 📄 ...                 # Исходный код клиента
│
├── 🖥️ server/                 # FastAPI сервер (Python)
│   ├── 📦 app/
│   │   ├── 🐍 __init__.py
│   │   ├── 🚀 main.py         # Основное приложение FastAPI
│   │   ├── 🗄️ database.py     # Подключение к БД
│   │   ├── 📊 models.py       # Модели данных
│   │   ├── 📋 schemas.py      # Pydantic схемы
│   │   ├── 🔗 dependencies.py # Зависимости приложения
│   │   └── 🛣️ routers/        # Маршруты API
│   │       ├── 🐍 __init__.py
│   │       ├── 🔐 auth.py     # Аутентификация
│   │       ├── 👥 users.py    # Пользователи
│   │       └── 💬 messages.py # Сообщения
│   ├── 📋 requirements.txt    # Зависимости Python
│   └── 🐳 Dockerfile         # Контейнеризация
│
├── 🤖 auth_bot/               # Telegram бот авторизации
│   ├── 🎯 handlers/           # Обработчики сообщений
│   │   ├── 🐍 __init__.py
│   │   ├── 🏁 start.py       # /start команда
│   │   ├── 📝 registration.py # Регистрация
│   │   └── 👤 account.py     # Управление аккаунтом
│   ├── 🐍 __init__.py
│   ├── 🚀 main.py            # Главный файл бота
│   ├── ⌨️ keyboards.py        # Инлайн-клавиатуры
│   ├── 🗄️ database.py        # Работа с БД
│   ├── ⚙️ config.py          # Конфигурация
│   └── 📋 requirements.txt   # Зависимости бота
│
├── 🗄️ database/              # База данных
│   ├── 📊 migrations/        # Миграции БД
│   │   ├── 1️⃣ 001_init_tables.sql
│   │   └── 2️⃣ 002_add_telegram_auth.sql
│   └── 🎯 init.sql           # Инициализация БД
│
├── 📚 docs/                  # Документация
│   ├── 📖 API.md            # API документация
│   ├── 🤖 BOT.md            # Документация бота
│   └── 🛠️ SETUP.md          # Руководство установки
│
├── ⚙️ .github/               # GitHub Actions
│   └── 🔧 workflows/
│       ├── 🚀 ci-cd.yml     # CI/CD пайплайн
│       └── ✅ tests.yml      # Автотесты
│
├── 🙈 .gitignore            # Git ignore правила
├── 🐳 docker-compose.yml    # Docker Compose
├── 🏗️ create_structure.py   # Скрипт создания структуры
└── 📖 README.md             # Этот файл
🚀 Быстрый старт
⚡ Мгновенный запуск
bash
# 1. Клонируйте репозиторий
git clone https://github.com/Rima7856/Projet-messenjer.git
cd Projet-messenjer

# 2. Создайте структуру проекта (если нужно)
python create_structure.py

# 3. Настройте окружение
cp .env.example .env
# Отредактируйте .env файл с вашими настройками

# 4. Запустите через Docker
docker-compose up -d
📋 Предварительные требования
🐍 Python 3.9+

🐳 Docker & Docker Compose

🤖 Telegram Bot Token (получить тут)

🗄️ PostgreSQL (опционально, можно через Docker)

🏗️ Архитектура системы
Diagram
Code











🛠️ Разработка
🐍 Установка зависимостей
bash
# Серверные зависимости
cd server
pip install -r requirements.txt

# Зависимости бота
cd ../auth_bot
pip install -r requirements.txt
🎯 Запуск в development режиме
bash
# Запуск сервера (http://localhost:8000)
cd server
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

# Запуск бота
cd ../auth_bot
python main.py

# Документация API будет доступна по:
# http://localhost:8000/docs
# http://localhost:8000/redoc
🐳 Docker разработка
bash
# Сборка и запуск
docker-compose up --build

# Остановка
docker-compose down

# Просмотр логов
docker-compose logs -f
📊 Компоненты системы
Компонент	Технологии	Назначение
📱 Client	Kotlin, Android SDK	Мобильное приложение мессенджера
🖥️ Server	FastAPI, PostgreSQL	Backend API и бизнес-логика
🤖 Auth Bot	Aiogram, Python	Telegram-авторизация и регистрация
🗄️ Database	PostgreSQL	Хранение данных пользователей и сообщений
📝 Документация
📖 API Documentation - Детальное описание API endpoints

🤖 Bot Guide - Настройка и работа с Telegram ботом

🛠️ Setup Guide - Полное руководство по установке

🤝 Вклад в проект
Мы приветствуем contributions! Вот как можно помочь:

🍴 Форкните репозиторий

🌿 Создайте feature ветку: git checkout -b feature/amazing-feature

💾 Закоммитьте изменения: git commit -m 'Add amazing feature'

📤 Запушьте ветку: git push origin feature/amazing-feature

🔄 Откройте Pull Request

🐛 Баги и фичи
Нашли баг или есть идея для улучшения? Создайте issue!

📄 Лицензия
Этот проект лицензирован под MIT License - см. файл LICENSE для деталей.

<div align="center">
Разработано с ❤️ Rima7856 👩‍💻

Если проект полезен - поставьте ⭐ на GitHub!

https://img.shields.io/github/stars/Rima7856/Projet-messenjer?style=social

</div> ```
🎨 Визуальные элементы включают:
Эмодзи-иконки для каждого типа файлов и папок

Цветовые коды в структуре проекта

Mermaid-диаграмма архитектуры системы

Badges с версиями технологий

Таблица компонентов системы

Центрированные заголовки и разделы

Ссылки на документацию

Красивые блоки кода с подсветкой синтаксиса

Такой README будет выглядеть профессионально и привлекательно на GitHub! 🚀

