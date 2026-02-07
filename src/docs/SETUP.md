## 🛠️ Разработка и быстрый старт (локально)


# Настройка окружения

```bash
# Создание окружения
python -m venv venv

# Активация окружения
venv\Scripts\activate  

# Зависимости сервера
pip install -r src/requirements/requirements.txt
```
# Запуск приложения

```bash
# Запуск сервера (из домашней директории cd .. после того шага)
python -m uvicorn src.app.main:app --reload

# Для отлючения сервера и бота надо Ctrl+C
^C

# Если терминал завис,то в другом окне терминала пишем
tasklist | findstr python # Windows
ps aux | grep python # Linux
# п.1

taskkill /PID {здесь номер второго столбца перед Console} /F
# Пример  taskkill /PID 27252 /F
# п.2
# Проверить, закончились процессы (п.1), если нет - п.2
 
taskkill /F /IM python.exe # Windows
pkill python # Linux (x2) !!!
# Все сессии в терминале

# безопасно завершает все python процессы из каталога проекта
ps -u rima -o pid,cmd | grep '/Ormatura_server' | grep python | awk '{print $1}' | xargs -r kill
```
