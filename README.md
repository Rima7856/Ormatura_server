<div align="center">

# 💬  Вас приветствет сервер Ormatura. Современный мессенджер для россиян



### Перед началом обязательно заполните файл .env в корне проекта!
</div>

## 🛠️ Быстрый старт (локально!!!)

```bash
# Создание образа
docker build -t ormatura_server_image .

# Запуск контейнера на Linux 
docker run -d \
  --name ormatura_server \
  -p 8000:8000 \
  --network host \
  -v "$PWD/DATABASE_MESSENGER:/app/DATABASE_MESSENGER" \
  --restart unless-stopped \
  --env-file .env \
  ormatura_server_image
  
GET http://0.0.0.0:8000/ # тут запуситься FastAPI

# Остановка контейнера
docker stop ormatura_server

# Удаление контейнера
docker rm ormatura_server

# Удаление образа
docker rmi ormatura_server_image


# Перезапукс контейнера
docker start ormatura_server

# Запуск контейнера на Windows (где -v - надо прописать путь к БД)
docker run -d `
  --name ormatura_server `
  -p 8000:8000 `
  --network host \ `
  -v "${PWD}\DATABASE_MESSENGER:/app/DATABASE_MESSENGER" `
  --restart unless-stopped `
  --env-file .env `
  ormatura_server_image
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

Логи: /src/core/logs/ (all.log, errors.log)


**Разработано [Ogle](https://github.com/Rima7856), [Mathew](https://github.com/matvejg23854-afk)** 👩‍💻

</div>
