#!/usr/bin/env python3
"""
Скрипт для создания структуры проекта мессенджера
Запустите: python create_structure.py
"""

import os
from pathlib import Path

def create_project_structure():
    """Создает структуру папок и файлов проекта"""
    
    # Основные директории
    directories = [
        "client/",
        "server/app/routers",
        "auth_bot/handlers",
        "database/migrations",
        "docs",
        ".github/workflows"
    ]
    
    # Файлы для создания
    files = [
        # Корневые файлы
        ".gitignore",
        "docker-compose.yml",
        "create_structure.py",
        
        # Сервер
        "server/requirements.txt",
        "server/Dockerfile",
        "server/app/__init__.py",
        "server/app/main.py",
        "server/app/database.py",
        "server/app/models.py",
        "server/app/schemas.py",
        "server/app/dependencies.py",
        "server/app/routers/__init__.py",
        "server/app/routers/auth.py",
        "server/app/routers/users.py",
        "server/app/routers/messages.py",
        
        # Telegram бот
        "auth_bot/__init__.py",
        "auth_bot/main.py",
        "auth_bot/keyboards.py",
        "auth_bot/database.py",
        "auth_bot/config.py",
        "auth_bot/requirements.txt",
        "auth_bot/handlers/__init__.py",
        "auth_bot/handlers/start.py",
        "auth_bot/handlers/registration.py",
        "auth_bot/handlers/account.py",
        
        # База данных
        "database/init.sql",
        "database/migrations/001_init_tables.sql",
        "database/migrations/002_add_telegram_auth.sql",
        
        # Документация
        "docs/API.md",
        "docs/BOT.md",
        "docs/SETUP.md",
        
        # GitHub Actions
        ".github/workflows/ci-cd.yml",
        ".github/workflows/tests.yml"
    ]
    
    print("🚀 Создание структуры проекта...")
    
    # Создаем директории
    for directory in directories:
        Path(directory).mkdir(parents=True, exist_ok=True)
        print(f"📁 Создана папка: {directory}")
    
    # Создаем файлы
    for file in files:
        Path(file).parent.mkdir(parents=True, exist_ok=True)
        Path(file).touch()
        print(f"📄 Создан файл: {file}")
    
    print("✅ Структура проекта создана успешно!")
    print("📋 Теперь заполните файлы содержимым")

if __name__ == "__main__":
    create_project_structure()
