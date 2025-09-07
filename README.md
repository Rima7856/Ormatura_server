# Projet-messenjer

## 🌳 Дерево зависимостей проекта

```mermaid
graph TD
    A[Android Client Kotlin] --> B[FastAPI Server]
    A --> C[Telegram Auth Bot]
    
    B --> D[PostgreSQL Database]
    C --> D
    
    subgraph "Server Features"
        B1[User Authentication]
        B2[Message Handling]
        B3[Real-time Communication]
    end
    
    subgraph "Bot Features"
        C1[User Registration]
        C2[Account Management]
        C3[Support System]
    end
    
    B --> B1
    B --> B2
    B --> B3
    
    C --> C1
    C --> C2
    C --> C3
    
    style A fill:#e1f5fe
    style B fill:#f3e5f5
    style C fill:#fff3e0
    style D fill:#c8e6c9
```

## 📁 Структура проекта

```
Projet-messenjer/
├── 📱 client/                 # Android приложение (Kotlin)
├── 🖥️ server/                 # FastAPI сервер
│   ├── app/
│   │   ├── routers/          # Эндпоинты API
│   │   ├── models.py         # Модели данных
│   │   └── main.py          # Главное приложение
│   └── requirements.txt     # Зависимости Python
├── 🤖 auth_bot/              # Telegram бот для авторизации
│   ├── handlers/            # Обработчики сообщений
│   ├── keyboards.py         # Клавиатуры бота
│   ├── database.py          # Работа с БД
│   └── main.py              # Главный файл бота
├── 🗃️ database/              # Скрипты базы данных
├── 📚 docs/                 # Документация
└── ⚙️ .github/              # GitHub Actions
```

## 🔄 Взаимодействие компонентов

```mermaid
sequenceDiagram
    participant User
    participant AndroidApp
    participant TelegramBot
    participant FastAPIServer
    participant PostgreSQL

    User->>TelegramBot: /start → Регистрация
    TelegramBot->>PostgreSQL: Сохранить данные пользователя
    PostgreSQL-->>TelegramBot: Подтверждение
    TelegramBot-->>User: Аккаунт создан
    
    User->>AndroidApp: Вход в приложение
    AndroidApp->>FastAPIServer: Запрос авторизации
    FastAPIServer->>PostgreSQL: Проверить учетные данные
    PostgreSQL-->>FastAPIServer: Данные пользователя
    FastAPIServer-->>AndroidApp: JWT токен
    AndroidApp-->>User: Успешный вход
```
