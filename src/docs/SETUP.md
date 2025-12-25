## 🛠️ Разработка и быстрый старт

```bash
# Создание окружения
python -m venv venv

# Активация окружения
venv\Scripts\activate  

# Зависимости сервера
pip install -r requirements/requirements.txt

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
```
