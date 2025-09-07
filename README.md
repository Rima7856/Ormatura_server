```markdown
# 🚀 Projet-messenjer - Modern Messenger

<div align="center">
  
![Python](https://img.shields.io/badge/Python-3.9+-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-0.68+-green)
![Kotlin](https://img.shields.io/badge/Kotlin-Android-orange)
![Aiogram](https://img.shields.io/badge/Aiogram-3.0+-blue)

</div>

## 📁 Project Structure

```
Projet-messenjer/
├── 📱 client/                 # Android App (Kotlin)
│   └── ...
│
├── 🖥️ server/                 # FastAPI Server
│   ├── 📦 app/
│   │   ├── 🐍 __init__.py
│   │   ├── 🚀 main.py
│   │   ├── 🗄️ database.py
│   │   ├── 📊 models.py
│   │   ├── 📋 schemas.py
│   │   ├── 🔗 dependencies.py
│   │   └── 🛣️ routers/
│   │       ├── 🔐 auth.py
│   │       ├── 👥 users.py
│   │       └── 💬 messages.py
│   ├── 📋 requirements.txt
│   └── 🐳 Dockerfile
│
├── 🤖 auth_bot/               # Telegram Auth Bot
│   ├── 🎯 handlers/
│   │   ├── 🏁 start.py
│   │   ├── 📝 registration.py
│   │   └── 👤 account.py
│   ├── 🐍 __init__.py
│   ├── 🚀 main.py
│   ├── ⌨️ keyboards.py
│   ├── 🗄️ database.py
│   ├── ⚙️ config.py
│   └── 📋 requirements.txt
│
├── 🗄️ database/              # Database
│   ├── 📊 migrations/
│   │   ├── 001_init_tables.sql
│   │   └── 002_add_telegram_auth.sql
│   └── 🎯 init.sql
│
├── 📚 docs/                  # Documentation
│   ├── 📖 API.md
│   ├── 🤖 BOT.md
│   └── 🛠️ SETUP.md
│
├── ⚙️ .github/
│   └── 🔧 workflows/
│       ├── 🚀 ci-cd.yml
│       └── ✅ tests.yml
│
├── 🙈 .gitignore
├── 🐳 docker-compose.yml
└── 📖 README.md
```

## 🚀 Quick Start

```bash
# Clone repository
git clone https://github.com/Rima7856/Projet-messenjer.git
cd Projet-messenjer

# Create project structure
python create_structure.py

# Setup environment
echo "BOT_TOKEN=your_bot_token" > .env

# Start with Docker
docker-compose up -d
```

## 🛠️ Development

```bash
# Server dependencies
cd server && pip install -r requirements.txt

# Bot dependencies  
cd ../auth_bot && pip install -r requirements.txt

# Run server
cd server && uvicorn app.main:app --reload

# Run bot
cd ../auth_bot && python main.py
```

## 📊 System Components

| Component | Tech Stack | Purpose |
|-----------|------------|---------|
| **📱 Client** | Kotlin, Android | Mobile messenger app |
| **🖥️ Server** | FastAPI, PostgreSQL | Backend API |
| **🤖 Auth Bot** | Aiogram, Python | Telegram authentication |
| **🗄️ Database** | PostgreSQL | Data storage |

---

<div align="center">

**Developed by [Rima7856](https://github.com/Rima7856)** 👩‍💻

</div>
```
