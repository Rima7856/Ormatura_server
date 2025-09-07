# Projet-messenjer 📱

Мессенджер с авторизацией через Telegram бота и Android клиентом.

## 🏗️ Структура проекта
Projet-messenjer/
├── client/ # Android-приложение на Kotlin
│ └── ... # Существующий код клиента
├── server/ # Серверная часть на Python (FastAPI)
│ ├── app/ # Основное приложение
│ │ ├── init.py
│ │ ├── main.py # Главный файл FastAPI
│ │ ├── database.py # Работа с БД
│ │ ├── models.py # Модели Pydantic/SQLAlchemy
│ │ ├── schemas.py # Схемы данных
│ │ ├── dependencies.py # Зависимости
│ │ └── routers/ # Эндпоинты API
│ │ ├── init.py
│ │ ├── auth.py # Авторизация
│ │ ├── users.py # Пользователи
│ │ └── messages.py # Сообщения
│ ├── requirements.txt # Зависимости сервера
│ └── Dockerfile # Докеризация сервера
├── auth_bot/ # Telegram-бот для авторизации
│ ├── handlers/ # Обработчики сообщений
│ │ ├── init.py
│ │ ├── start.py # Обработчик /start
│ │ ├── registration.py # Регистрация
│ │ └── account.py # Управление аккаунтом
│ ├── init.py
│ ├── main.py # Главный файл бота
│ ├── keyboards.py # Клавиатуры бота
│ ├── database.py # Работа с БД
│ ├── config.py # Конфигурация
│ └── requirements.txt # Зависимости бота
├── database/ # База данных
│ ├── migrations/ # Миграции
│ │ ├── 001_init_tables.sql
│ │ └── 002_add_telegram_auth.sql
│ └── init.sql # Инициализация БД
├── docs/ # Документация
│ ├── API.md # API документация
│ ├── BOT.md # Документация бота
│ └── SETUP.md # Инструкция по установке
├── .github/ # GitHub Actions
│ └── workflows/
│ ├── ci-cd.yml # CI/CD pipeline
│ └── tests.yml # Тестирование
├── .gitignore # Git ignore правила
├── docker-compose.yml # Docker Compose
├── create_structure.py # Скрипт создания структуры
└── README.md # Этот файл

text

## 🚀 Быстрый старт

### Предварительные требования
- Python 3.9+
- Docker и Docker Compose
- Telegram Bot Token

### Установка

1. **Клонируйте репозиторий:**
   ```bash
   git clone https://github.com/Rima7856/Projet-messenjer.git
   cd Projet-messenjer
